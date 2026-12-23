# -*- coding: utf-8 -*-
"""Woechentliche Pruefung der Edison-Quellen (Nutzerwunsch 22.12.2026: montags 00:01 Uhr, nur .txt, keine Uebersetzung).

Laeuft als GitHub Action im Repository der Seite (.github/workflows/rulings-pruefung.yml, jeden Montag 00:01 Uhr deutscher Zeit).
Ruft alle Quellen ab, die die Seite nutzt, vergleicht sie mit dem zuletzt gespeicherten Stand und schreibt jede
Aenderung in eine von drei Textdateien in data/update/:
  rulings.txt  Card Rulings edisonformat.com/.net, Errata, ygoretroformat, Damage Step, Bannliste
  text.txt     Kartentext (edisonformat.com) und Edison-Accurate PSCT (edisonformat.net), neue/entfernte Karten
  faq.txt      FAQ / Card Interactions und Regelthemen (edisonrulings.org)
Jeder Eintrag nennt fuer Englisch und Deutsch die Datei in data/js/, die Karte bzw. FAQ, das Feld, die Zeile und den
Text zum Suchen und Ersetzen. Englisch: ALT und NEU aus der Quelle. Deutsch: jetziger Text, an der neuen Stelle der
Platzhalter PH. Es wird nichts uebersetzt und nichts an den Datendateien geaendert.

Verglichen wird Quelle mit Quelle (alter Stand gegen neuen Stand), nicht Quelle mit Seite: eigene Korrekturen,
bewusst entfernte Karten/FAQs und von Hand eingetragene Texte tauchen deshalb nicht jede Woche wieder auf.
Der gespeicherte Stand (gzip-JSON je Quelle, meta.json, protokoll.txt) liegt im Branch "rulings-stand": der Workflow
holt ihn in einen eigenen Ordner und uebergibt ihn mit --stand (seit 22.12.2026, vorher .github/rulings-stand/, das ein
Upload geloescht hatte). Ohne --stand (z. B. lokal): .github/rulings-stand/ im Hauptordner der Seite.

Aufrufe (Python 3.9+, pip install beautifulsoup4 lxml):
  python data/update/pruefung.py --stand ORDNER      Wochenlauf, Stand in ORDNER (so ruft die Action es auf)
  python data/update/pruefung.py                     Wochenlauf, Stand in .github/rulings-stand/
  python pruefung.py --root ORDNER                   Wochenlauf fuer eine Seite in ORDNER
  python pruefung.py abruf ZIEL [teil,teil]          nur abrufen nach ZIEL (Test)
  python pruefung.py vergleich ALT NEU --root ORDNER --ziel ZIEL   zwei Staende vergleichen, .txt nach ZIEL (Test)
Quellen: edisonformat.com (8 Ruling-Seiten, Relevant + Functional Errata), edisonformat.net (EdisonCards.json,
Damage-Step-Daten, Rulings/PSCT ueber raw.githubusercontent.com/MikaMikaDE/mikaRulings), edisonrulings.org (FAQ,
Regelthemen, Themen), ygoretroformat.com (Rulings-API)."""
import concurrent.futures as cf
import datetime
import difflib
import gzip
import json
import os
import re
import shutil
import sys
import tempfile
import time
import unicodedata
import urllib.request

UA = 'edison-rulings-pruefung/1.0'  # 'Mozilla/5.0 (compatible; ...)' sperrt edisonformat.com (403)
COM = 'https://www.edisonformat.com/rulings/'
COM_PAGES = ['individual-rulings-a-c', 'individual-rulings-d-e', 'individual-rulings-f-h', 'individual-rulings-i-k',
             'individual-rulings-l-o', 'individual-card-rulings-p-r', 'individual-card-rulings-s-t', 'rules-u-z']
FUNC_ERRATA = 'https://www.edisonformat.com/functional-errata.html'
NET_CARDS = 'https://edisonformat.net/data/json/EdisonCards.json'
NET_SUBSTEP = 'https://edisonformat.net/rules/compendium/app/substep-cards.json'
MIKA = 'https://raw.githubusercontent.com/MikaMikaDE/mikaRulings/main/cards/{}.json'
ORG = 'https://edisonrulings.org/data/'
YRF = 'https://ygoretroformat.com/wp-json/pcf/v1/rulings?format=edison&page={}'
PH = '»HIER DEUTSCH EINTRAGEN«'  # Platzhalter fuer den deutschen Text, den der Nutzer selbst schreibt
TEILE = ('com', 'errata', 'net', 'substep', 'faq', 'rules', 'tags', 'yrf')
DATEI = {'rulings': 'rulings.txt', 'texte': 'text.txt', 'faq': 'faq.txt'}  # Namen vom Nutzer (22.12.2026)

P = {}  # Pfade, gesetzt von pfade()


def pfade(root, stand=None):
    root = os.path.abspath(root)
    P['root'] = root
    P['js'] = os.path.join(root, 'data', 'js') + os.sep
    P['upd'] = os.path.join(root, 'data', 'update') + os.sep
    P['stand'] = (os.path.abspath(stand) if stand else os.path.join(root, '.github', 'rulings-stand')) + os.sep


def heute():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('Europe/Berlin'))
    except Exception:  # noqa: BLE001
        return datetime.datetime.now(datetime.timezone.utc)


# ---------------------------------------------------------------- Abruf
def get(url, tries=5, wait=2.0, timeout=60):
    err = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(wait * (k + 1))
    raise RuntimeError(f'{url}: {err}')


def getj(url, **kw):
    return json.loads(get(url, **kw).decode('utf-8'))


ALLOW = {'ul', 'ol', 'li', 'em', 'strong', 'b', 'i', 'u', 'br', 'p', 'a', 'sup', 'sub'}


LINKS = 2  # Stand der Link-Regeln in clean(); steht je Quelle in meta.json (fehlt dort = 1, siehe vergleich())


def link(href):
    """Linkziel wie in den Kartendaten (seit 23.12.2026): https bleibt, web.archive.org wird https (dazu "http:/" in der
    archivierten Adresse repariert), /home/… wird https://www.edisonformat.com/home/…, andere http-Ziele bleiben (z. B.
    duelistgroundz.com, die Quellenverweise [REF] sollen nicht verloren gehen); alles andere (mailto:, #…) kein Link."""
    href = (href or '').strip()
    if href.startswith('/') and not href.startswith('//'):
        return 'https://www.edisonformat.com' + href
    href = re.sub(r'^http://web\.archive\.org/', 'https://web.archive.org/', href)
    href = re.sub(r'^(https://web\.archive\.org/web/\d+[a-z_]*/https?:/)(?!/)', r'\1/', href)
    return href if re.match(r'https?://', href) else None


def clean(html):  # so stehen "r" und "er" in den Kartendaten (wie beim Bau der Seite)
    from bs4 import BeautifulSoup
    s = BeautifulSoup(html, 'lxml')
    for t in s.find_all(True):
        if t.name in ('html', 'body'):
            continue
        if t.name in ('script', 'style', 'img', 'iframe'):
            t.decompose()
            continue
        if t.name not in ALLOW:
            t.unwrap()
            continue
        href = t.get('href') if t.name == 'a' else None
        t.attrs = {}
        if t.name == 'a':
            href = link(href)
            if href:  # Reihenfolge der Attribute wie in data/js/cards-*.js
                t['href'] = href
                t['rel'] = 'noopener'
                t['target'] = '_blank'
            else:
                t.unwrap()
    b = s.body
    return (b.decode_contents() if b else '').replace('\xa0', ' ').strip()


def abruf_com():
    """Je Karte: Name, Kartentext (em) und Rulings (HTML) von den 8 Ruling-Seiten."""
    from bs4 import BeautifulSoup, Tag
    out = []
    for pg in COM_PAGES:
        s = BeautifulSoup(get(COM + pg).decode('utf-8'), 'lxml')
        bc = s.select_one('.blog-content')
        if bc is None:
            raise RuntimeError(f'edisonformat.com/{pg}: Aufbau unbekannt (.blog-content fehlt)')
        cur = None
        n0 = len(out)
        for p in bc.find_all('div', class_='paragraph'):
            for ch in p.children:
                if isinstance(ch, Tag) and ch.name in ('strong', 'b'):
                    name = ch.get_text(' ', strip=True)
                    if not name:
                        continue
                    cur = {'name': name, 'text': '', 'html': '', 'pg': pg}
                    out.append(cur)
                elif cur is None:
                    continue
                elif isinstance(ch, Tag) and ch.name == 'em' and not cur['text'] and not cur['html']:
                    cur['text'] = ch.get_text(' ', strip=True)
                elif isinstance(ch, Tag) and ch.name in ('ul', 'ol'):
                    cur['html'] += str(ch)
                elif isinstance(ch, Tag) and ch.name == 'br':
                    pass
                else:
                    t = ch.get_text(' ', strip=True) if isinstance(ch, Tag) else str(ch).strip()
                    if t:
                        cur['html'] += '<p>' + (str(ch) if isinstance(ch, Tag) else t) + '</p>'
        if len(out) - n0 < 40:  # jede Seite hat ueber 100 Karten; weniger = Seite nur teilweise geladen oder umgebaut
            raise RuntimeError(f'edisonformat.com/{pg}: nur {len(out) - n0} Karten gefunden')
        time.sleep(0.5)
    for c in out:
        c['html'] = clean(c['html'])
    return out


def abruf_errata():
    from bs4 import BeautifulSoup
    res = {}
    for key, url in (('relevant', COM + 'relevant-errata'), ('functional', FUNC_ERRATA)):
        s = BeautifulSoup(get(url).decode('utf-8'), 'lxml')
        root = s.select_one('.blog-content') or s
        lst = []
        for h in root.find_all('h2', class_='wsite-content-title'):
            name = h.get_text(' ', strip=True).replace('\xa0', ' ')
            if name in ('Functional Errata', 'Relevant Errata', 'Relevant Functional Errata'):
                continue
            parts = []
            for sib in h.find_next_siblings():
                if sib.name == 'h2':
                    break
                if 'paragraph' in (sib.get('class') or []):
                    parts.append(sib.decode_contents())
            lst.append({'name': name, 'html': clean(''.join('<div>' + p + '</div>' for p in parts))})
        if not lst:
            raise RuntimeError(f'{url}: keine Errata gefunden')
        res[key] = lst
    return res


def abruf_net():
    cards = getj(NET_CARDS)
    if not isinstance(cards, list) or len(cards) < 3000:
        raise RuntimeError('EdisonCards.json: unerwarteter Inhalt')

    def one(c):
        d = getj(MIKA.format(c['id']), tries=4)
        return str(c['id']), {'name': c.get('Name', ''), 'psct': (d.get('PSCT') or {}).get('Edison', ''),
                              'rul': (d.get('Rulings') or {}).get('Edison', '')}

    mika, fehler = {}, []
    with cf.ThreadPoolExecutor(8) as ex:
        futs = {ex.submit(one, c): c for c in cards}
        for f in cf.as_completed(futs):
            try:
                k, v = f.result()
                mika[k] = v
            except Exception as e:  # noqa: BLE001
                fehler.append(str(futs[f].get('id')) + ': ' + str(e)[:120])
    if len(fehler) > 20:
        raise RuntimeError(f'mikaRulings: {len(fehler)} Karten nicht abrufbar, z. B. {fehler[:3]}')
    return {'cards': cards, 'mika': dict(sorted(mika.items())), 'fehlend': sorted(fehler)}


def abruf_yrf():
    from bs4 import BeautifulSoup
    first = getj(YRF.format(1))
    pages = int(first.get('pages') or 1)
    raw = [first]
    for p in range(2, pages + 1):
        time.sleep(1.0)  # die Seite drosselt bei schnellen Abrufen
        raw.append(getj(YRF.format(p), tries=6, wait=5.0))
    out = []
    for d in raw:
        for it in d.get('items') or []:
            s = BeautifulSoup(it.get('content') or '', 'html.parser')
            title = BeautifulSoup(it.get('title') or '', 'html.parser').get_text()
            for r in s.select('.pcf-ruling-item'):
                f = r.get('data-formats', '')
                if 'edison' not in f.split():
                    continue
                p = r.find('p')
                out.append({'id': r.get('id') or '', 'c': title, 'kind': it.get('kind', ''), 'cardId': it.get('cardId'),
                            'url': it.get('url', ''), 'f': f, 'en': p.get_text().strip() if p else ''})
    total = int(first.get('total') or 0)
    n = sum(len(d.get('items') or []) for d in raw)
    if total and n < total * 0.95:
        raise RuntimeError(f'ygoretroformat: nur {n} von {total} Eintraegen geladen')
    return out


JOBS = {
    'com': abruf_com,
    'errata': abruf_errata,
    'net': abruf_net,
    'substep': lambda: getj(NET_SUBSTEP),
    'faq': lambda: getj(ORG + 'interactions.json')['interactions'],
    'rules': lambda: getj(ORG + 'edison_rules.json'),
    'tags': lambda: getj(ORG + 'rule_tags.json'),
    'yrf': abruf_yrf,
}


def _count(k, data):
    if k == 'net':
        return len(data['mika'])
    if k == 'errata':
        return sum(len(v) for v in data.values())
    if k == 'rules':
        return len(data.get('topics') or [])
    return len(data) if isinstance(data, (list, dict)) else 1


def speichere(d, k, data):
    """gzip ohne Zeitstempel und JSON mit fester Reihenfolge: gleicher Inhalt = gleiche Bytes (kein Git-Commit)."""
    with open(d + k + '.json.gz', 'wb') as raw, gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as f:
        f.write(json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8'))


def lade(d, k):
    p = d + k + '.json.gz'
    if not os.path.exists(p):
        return None
    with gzip.open(p, 'rt', encoding='utf-8') as f:
        return json.load(f)


def abruf(d, nur=None, log=print):
    os.makedirs(d, exist_ok=True)
    meta = {'zeit': heute().isoformat(timespec='minutes'), 'fehler': {}, 'anzahl': {}}
    if nur and os.path.exists(d + 'meta.json'):
        meta = json.load(open(d + 'meta.json', encoding='utf-8'))
    for k, fn in JOBS.items():
        if nur and k not in nur:
            continue
        meta['fehler'].pop(k, None)
        t0 = time.time()
        try:
            data = fn()
            speichere(d, k, data)
            meta['anzahl'][k] = _count(k, data)
            if k in ('com', 'errata'):  # nur diese beiden laufen durch clean()
                meta.setdefault('links', {})[k] = LINKS
            log(f'{k}: ok ({meta["anzahl"][k]}) {time.time() - t0:.0f}s')
        except Exception as e:  # noqa: BLE001
            meta['fehler'][k] = str(e)[:500]
            log(f'{k}: FEHLER {e}')
    json.dump(meta, open(d + 'meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    return meta


# ---------------------------------------------------------------- Seitendateien (data/js/*)
def T(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())


def norm_com(s):
    s = unicodedata.normalize('NFKD', s.replace('’', "'")).lower().replace('&', 'and')
    s = re.sub(r'\(.*?\)', '', s)
    return re.sub(r'[^a-z0-9αβγ]', '', s)


# Schreibweisen auf edisonformat.com -> Name in den Kartendaten
COM_ALIAS = {'PALADIN OF CURSED DRAGON': 'Paladin of the Cursed Dragon', 'ROAR OF THE EARTHBOUND': 'Roar of the Earthbound Immortal',
             'SHREDDER': 'Shreddder', 'AMAZON ARCHER': 'Amazoness Archer', 'ARMITYLE THE CHAOS PHANTOM': 'Armityle the Chaos Phantasm',
             'BEAST KING BARBAROS UR': 'Beast Machine King Barbaros Ür', 'BLACKWING - SILVERWIND THE ASCENDENT': 'Blackwing - Silverwind the Ascendant',
             'CEMETERY BOMB': 'Cemetary Bomb', 'CLIFF THE TRAP REMOVER': 'Dark Scorpion - Cliff the Trap Remover', 'DESTRUCTION POTION': 'Destruct Potion',
             'FALCHIONβ': 'Falchion Beta', 'FLINT MISSLE': 'Flint Missile', 'GRAVEKEEPER’S STEELE': "Gravekeeper's Stele", 'IVE SHACKLES': 'Ivy Shackles',
             'KOA’KI MEIRU URKNIGHT': "Koa'ki Meiru Urnight", 'LEVEL RETURNER': 'Level Retuner', 'OGRE OF SCARLET SORROW': 'Ogre of the Scarlet Sorrow',
             'NURSE REFICULE THE FALLEN ONE (erratum: "Darklord Nurse Reficule")': 'Darklord Nurse Reficule',
             'DARKLORD NURSE REFICULE (original name: Nurse Reficule the Fallen One)': 'Darklord Nurse Reficule',
             # die Seite fuehrt diese Karten unter dem alten bzw. US-Namen
             'NULL AND VOID': 'Muko', 'RED-EYES B. CHICK': "Black Dragon's Chick", 'HIDDEN BOOK OF SPELL': 'Hidden Spellbook',
             'CRYSTAL COUNTER': 'Counter Gem', 'SKULL ZOMA': 'Zoma the Spirit', "EARTHBOUND SPIRIT'S INVITATION": 'Call of the Earthbound'}
NETALIAS = {'B. Skull Dragon (Archfiend)': 'Black Skull Dragon', 'Kinetic Soldier (Cipher Soldier)': 'Cipher Soldier'}


class DateiFehler(Exception):
    pass


def _load_var(path, var, end=None):
    if not os.path.exists(path):
        raise DateiFehler(f'{os.path.relpath(path, P["root"])} fehlt.')
    s = open(path, encoding='utf-8').read()
    try:
        a = s.index('window.' + var + '=') + len('window.' + var + '=')
        b = s.index(end, a) if end else len(s)
    except ValueError:
        raise DateiFehler(f'{os.path.relpath(path, P["root"])}: "window.{var}=" nicht gefunden.') from None
    try:
        return s, json.loads(s[a:b].rstrip().rstrip(';'))
    except json.JSONDecodeError as e:
        ln = s[:a + e.pos].count('\n') + 1
        raise DateiFehler(f'{os.path.relpath(path, P["root"])} lässt sich nicht lesen, Zeile {ln}: {e.msg}. Häufigste Ursache: '
                          f'ein gerades Anführungszeichen ohne \\ davor oder ein fehlendes/zusätzliches Komma.') from None


def _card_lines(text):
    """Je Karte: Zeile von "name", von "page" und je page-Feld (erste, letzte Zeile), 1-basiert."""
    lines = text.split('\n')
    res, cur, ind = [], None, None
    i = 0
    while i < len(lines):
        ln = lines[i]
        if re.fullmatch(r'\s*\{', ln):
            cur = {'start': i + 1, 'name': None, 'f': {}, 'page': None, 'leer': False}
            res.append(cur)
            ind = None
        elif cur is not None and re.match(r'\s*"name": ', ln) and cur['name'] is None:
            cur['name'] = i + 1
        elif cur is not None and re.match(r'\s*"page": ', ln):
            cur['page'] = i + 1
            cur['leer'] = ln.rstrip().rstrip(',').endswith(('{}', 'null'))
            nxt = lines[i + 1] if i + 1 < len(lines) else ''
            ind = re.match(r'\s*', nxt).group(0) if not cur['leer'] else None
        elif cur is not None and ind is not None and ln.startswith(ind + '"') and not ln.startswith(ind + ' ') and not ln.startswith(ind + '\t'):
            m = re.match(re.escape(ind) + r'"([^"]+)": ', ln)
            if m:
                a = i
                if ln.rstrip().rstrip(',').endswith(('[', '{')):
                    j = i + 1
                    while j < len(lines) and not re.match(re.escape(ind) + r'[\]\}]', lines[j]):
                        j += 1
                    i = j
                cur['f'][m.group(1)] = (a + 1, i + 1)
        i += 1
    return res, lines


class Seite:
    def __init__(self):
        J = P['js']
        self.en_txt, self.EN = _load_var(J + 'cards-en.js', 'EDCARDS')
        self.de_txt, self.DE = _load_var(J + 'cards-de.js', 'EDCARDS_DE')
        self.en_l, self.en_lines = _card_lines(self.en_txt)
        self.de_l, self.de_lines = _card_lines(self.de_txt)
        if not (len(self.en_l) == len(self.EN) and len(self.de_l) == len(self.DE) == len(self.EN)):
            raise DateiFehler('cards-en.js und cards-de.js passen nicht zusammen (unterschiedlich viele Karten).')
        self.exact, self.tmap, self.lower = {}, {}, {}
        for i, e in enumerate(self.EN):
            pg = e.get('page')
            if not pg:  # leere Alt-Eintraege (bis 22.12.2026 in cards-*.js): nie als Treffer, sonst landet die Zeile dort
                continue
            for n in [e.get('name'), pg.get('en'), pg.get('nn')] + list(pg.get('al') or []):
                if n:
                    self.exact.setdefault(n, i)
                    self.lower.setdefault(n.lower(), i)
                    self.tmap.setdefault(T(n), set()).add(i)
        fe_txt, self.FE = _load_var(J + 'faq-en.js', 'EDFAQ', 'window.EDRULES')
        fd_txt, self.FD = _load_var(J + 'faq-de.js', 'EDFAQ_DE', 'window.EDRULES_DE')
        _, self.RE = _load_var(J + 'faq-en.js', 'EDRULES')
        _, self.RD = _load_var(J + 'faq-de.js', 'EDRULES_DE')
        self.fe_lines, self.fd_lines = fe_txt.split('\n'), fd_txt.split('\n')
        self.fe_by = {it['i']: it for it in self.FE['items']}
        self.fd_by = {it['i']: it for it in self.FD['items']}
        rx = re.compile(r'\s*\{"i":\s*"([^"]+)"')
        self.fe_ln = {m.group(1): n + 1 for n, l in enumerate(self.fe_lines) for m in [rx.match(l)] if m}
        self.fd_ln = {m.group(1): n + 1 for n, l in enumerate(self.fd_lines) for m in [rx.match(l)] if m}

        def rules_ln(lines, var):
            start = next((n for n, l in enumerate(lines) if l.startswith('window.' + var)), len(lines))
            return {m.group(1): n + 1 for n, l in enumerate(lines) if n > start for m in [re.match(r'\s*"id": "([^"]+)"', l)] if m}
        self.re_ln = rules_ln(self.fe_lines, 'EDRULES=')
        self.rd_ln = rules_ln(self.fd_lines, 'EDRULES_DE=')
        self.faq_items_line = next((n + 1 for n, l in enumerate(self.fe_lines) if l.startswith('"items":')), None)
        self.faqd_items_line = next((n + 1 for n, l in enumerate(self.fd_lines) if l.startswith('"items":')), None)
        self.platzhalter = self.de_txt.count(PH) + fd_txt.count(PH) + self.en_txt.count(PH) + fe_txt.count(PH)

    def find(self, name, extra=()):
        for n in (name,) + tuple(extra):
            if not n:
                continue
            if n in self.exact:
                return self.exact[n]
            if n.lower() in self.lower:
                return self.lower[n.lower()]
            s = self.tmap.get(T(n))
            if s and len(s) == 1:
                return next(iter(s))
        return None

    def find_com(self, name):
        k = COM_ALIAS.get(name) or COM_ALIAS.get(name.upper())
        i = self.find(k or name)
        if i is None:
            nn = norm_com(k or name)
            hits = [j for j, e in enumerate(self.EN) if e.get('page') and norm_com(e['page'].get('en', '')) == nn]
            i = hits[0] if len(hits) == 1 else None
        return i

    def find_net(self, name):
        return self.find(name, (NETALIAS.get(name), re.sub(r'\s*\(Archfiend\)$', '', name)))

    def pe(self, i):
        return (self.EN[i].get('page') or {}) if i is not None else {}

    def pd(self, i):
        return (self.DE[i].get('page') or {}) if i is not None else {}

    def de_name(self, i):
        return (self.pd(i).get('de') or '') if i is not None else ''


# ---------------------------------------------------------------- Textstuecke und Einsetzen der Aenderung
TAG = re.compile(r'<(/?)(ul|ol|li|p|hr)\b[^>]*>', re.I)


def sp_html(h):
    """Textstuecke zwischen ul/ol/li/p/hr-Tags als (anfang, ende) im String."""
    segs, pos = [], 0
    for m in TAG.finditer(h):
        segs.append((pos, m.start()))
        pos = m.end()
    segs.append((pos, len(h)))
    return [(a, b) for a, b in segs if h[a:b].strip()]


def sp_lines(t):
    out, pos = [], 0
    for line in t.split('\n'):
        out.append((pos, pos + len(line)))
        pos += len(line) + 1
    return out


def sp_one(t):
    return [(0, len(t))] if t.strip() else []


def nz(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def _eqmap(a, b):
    m = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1):
                m[i1 + k] = j1 + k
    return m


def rebuild(sp, old, new, site_en, site_de=None):
    """Neuer EN- und DE-Wert auf Basis der jetzigen Seitentexte. Die Aenderung der Quelle (alt -> neu) wird zwischen
    unveraenderten Nachbar-Stuecken ("Anker") eingesetzt: Stuecke, die gleich bleiben, behalten den Wortlaut der Seite
    (eigene Korrekturen und die deutsche Uebersetzung bleiben), neue/geaenderte Stuecke kommen auf Englisch aus der
    Quelle und auf Deutsch als Platzhalter PH. Rueckgabe: (neu_en | None, neu_de | None, hinweise)."""
    old, new, site_en = old or '', new or '', site_en or ''
    o, n, e = sp(old), sp(new), sp(site_en)
    O_, N_, E_ = [nz(old[a:b]) for a, b in o], [nz(new[a:b]) for a, b in n], [nz(site_en[a:b]) for a, b in e]
    hin = []
    d = sp(site_de) if site_de else None
    de_ok = site_de is not None and d is not None and len(d) == len(e)
    if site_de and not de_ok:
        hin.append('Deutsch: Das deutsche Feld ist anders aufgebaut als das englische. Stelle bitte von Hand suchen.')
    ops = difflib.SequenceMatcher(None, O_, N_, autojunk=False).get_opcodes()
    o2n = _eqmap(O_, N_)
    n2o = {v: k for k, v in o2n.items()}
    o2e = _eqmap(O_, E_)
    anchors = [i for i in range(len(o)) if i in o2n and i in o2e]
    gaps = set()
    for tag, i1, i2, j1, j2 in ops:
        if tag == 'equal':
            continue
        L = max((a for a in anchors if a < i1), default=None)
        R = min((a for a in anchors if a >= i2), default=None)
        gaps.add((L, R))
    if not gaps:
        return site_en, site_de, hin
    rep_en, rep_de = [], []
    for L, R in gaps:
        es = e[o2e[L]][1] if L is not None else 0
        ee = e[o2e[R]][0] if R is not None else len(site_en)
        ns = n[o2n[L]][1] if L is not None else 0
        ne = n[o2n[R]][0] if R is not None else len(new)
        if es > ee:
            return None, None, hin + ['Englisch: Die Reihenfolge in deiner Datei weicht von der Quelle ab. Bitte von Hand anpassen.']
        lo = o2n[L] + 1 if L is not None else 0
        hi = o2n[R] if R is not None else len(n)
        if any(i in o2n and i not in o2e for i in range((L + 1) if L is not None else 0, R if R is not None else len(o))):
            hin.append('In diesem Abschnitt weicht deine Datei schon vom alten Quelltext ab (eigene Korrektur?). NEU bitte gegenlesen.')
        pe_, pd_, cur = [], [], ns
        for j in range(lo, hi):
            a, b = n[j]
            pe_.append(new[cur:a])
            pd_.append(new[cur:a])
            i = n2o.get(j)
            if i is not None and i in o2e:
                ea, eb = e[o2e[i]]
                pe_.append(site_en[ea:eb])
                pd_.append(site_de[d[o2e[i]][0]:d[o2e[i]][1]] if de_ok else PH)
            else:
                pe_.append(new[a:b])
                pd_.append(re.match(r'\s*', new[a:b]).group(0) + PH)
            cur = b
        pe_.append(new[cur:ne])
        pd_.append(new[cur:ne])
        rep_en.append((es, ee, ''.join(pe_)))
        if de_ok:
            ds_ = d[o2e[L]][1] if L is not None else 0
            de_ = d[o2e[R]][0] if R is not None else len(site_de)
            rep_de.append((ds_, de_, ''.join(pd_)))
    out_en = site_en
    for a, b, t in sorted(rep_en, reverse=True):
        out_en = out_en[:a] + t + out_en[b:]
    out_de = None
    if de_ok:
        out_de = site_de
        for a, b, t in sorted(rep_de, reverse=True):
            out_de = out_de[:a] + t + out_de[b:]
    return out_en, out_de, hin


def ph_only(sp, new):
    """Neuer deutscher Wert ohne Vorlage: Geruest der Quelle, jedes Textstueck = Platzhalter."""
    new = new or ''
    out, cur = [], 0
    for a, b in sp(new):
        out.append(new[cur:a] + re.match(r'\s*', new[a:b]).group(0) + PH)
        cur = b
    out.append(new[cur:])
    return ''.join(out)


def esc(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def snippet(old, new, linetext):
    """Kleinster eindeutiger Such-/Ersetz-Ausschnitt, so wie er in der Datei steht (JSON-maskiert)."""
    A, B = esc(old), esc(new)
    n = min(len(A), len(B))
    p = 0
    while p < n and A[p] == B[p]:
        p += 1
    q = 0
    while q < n - p and A[len(A) - 1 - q] == B[len(B) - 1 - q]:
        q += 1
    ra, rb = len(A) - q, len(B) - q

    def left(pos):  # an den Anfang eines Textstuecks (nach > oder \n)
        best = 0
        for m in re.finditer(r'>|\\n', A[:pos]):
            best = m.end()
        return best

    def right(pos):
        m = re.search(r'<|\\n', A[pos:])
        return pos + m.start() if m else len(A)

    L = left(p)
    R = right(ra)
    k = R - ra
    while True:
        s_old, s_new = A[L:R], B[L:rb + k]
        if len(s_old) >= 12 and linetext.count(s_old) == 1:
            return s_old, s_new
        if L == 0 and R == len(A):
            return s_old, s_new
        if L > 0:
            L = left(L - 2) if L > 2 else 0
        else:
            R2 = right(R + 1) if R < len(A) else R
            k += R2 - R
            R = R2


# ---------------------------------------------------------------- Damage Step (wie build/fix_quellen8.py der Seite)
DS_NAME_FIX = {'Sasuke Samurai 3': 'Sasuke Samurai #3', 'Sasuke Samurai 4': 'Sasuke Samurai #4',
               'Aztekipete, the Worm Warrior': 'Aztekipede, the Worm Warrior', 'Dark Scorpion - Menae the Thorn': 'Dark Scorpion - Meanae the Thorn',
               'Dark Scorpion Brothers': 'Dark Scorpion Burglars', 'Elemetal HERO Knospe': 'Elemental HERO Knospe',
               'Elemental HERO Posion Rose': 'Elemental HERO Poison Rose', 'Morphing Jar 2': 'Morphing Jar #2',
               'Shadow Tamer (Archfiend)': 'Shadow Tamer', 'Flying Kamakiri 1': 'Flying Kamakiri #1'}
DS_STEP = {'1': ('Start of the Damage Step', 'Beginn des Damage Step'), '3': ('Before Damage Calculation', 'Vor der Schadensberechnung'),
           '5': ('After Damage Calculation', 'Nach der Schadensberechnung'), '6': ('Resolve Effects', 'Effekte abhandeln'),
           '7': ('End of the Damage Step', 'Ende des Damage Step')}
DS_TYPE = {'mandatory': ('mandatory', 'verpflichtend'), 'optional': ('optional', 'optional')}
DS_ROLE = {'Attacker': ('as the attacking monster', 'als angreifendes Monster'), 'Defender': ('as the attacked monster', 'als angegriffenes Monster')}
DS_LEFT = ('not if either monster left the field before substep 7', 'nicht, wenn eines der beiden Monster vor Teilschritt 7 das Spielfeld verlassen hat')
DS_EXTRA_DE = {
    "Also, Ally of Justice Catastor's effect will not trigger at all if it's not battling a DARK monster.":
        'Außerdem wird der Effekt von „{de}“ gar nicht aktiviert, wenn er nicht gegen ein FINSTERNIS-Monster kämpft.',
    "Also, Exploder Dragonwing's effect does not trigger at all unless the other monster has the correct ATK points.":
        'Außerdem wird der Effekt von „{de}“ gar nicht aktiviert, wenn das andere Monster nicht die passenden ATK hat.',
    "Also, Gundari's effect does not trigger at all unless the other monster is a Synchro Monster.":
        'Außerdem wird der Effekt von „{de}“ gar nicht aktiviert, wenn das andere Monster kein Synchromonster ist.',
    'XX-Saber Fulhelmknight can even target itself in the GY if it was destroyed in an earlier substep, as long as it destroyed a monster by battle.':
        '„{de}“ kann sogar sich selbst im Friedhof als Ziel wählen, wenn er in einem früheren Teilschritt zerstört wurde, solange er ein Monster durch Kampf zerstört hat.',
}
DS_AMARYLLIS = (
    'Special case · mandatory · when attacking: its 1st effect (continuous) applies at the start of substep 5 '
    '(After Damage Calculation) and does not start a chain · when attacked and destroyed by battle: substep 7 (End of the Damage Step)',
    'Sonderfall · verpflichtend · als angreifendes Monster: der 1. Effekt (Dauereffekt) gilt zu Beginn von Teilschritt 5 '
    '(Nach der Schadensberechnung) und beginnt keine Kette · als angegriffenes Monster, wenn es durch Kampf zerstört wird: '
    'Teilschritt 7 (Ende des Damage Step)')


def ds_lines(x, de_name):
    """Eine Quellzeile -> (EN-Zeile, DE-Zeile). Unbekanntes wird PH."""
    if x.get('Step') == 'Special':
        return DS_AMARYLLIS if x.get('Name') == 'Phoenixian Cluster Amaryllis' else (json.dumps(x, ensure_ascii=False), PH)
    s = str(x.get('Step'))
    st = DS_STEP.get(s, (s, s))
    ty = DS_TYPE.get(x.get('Type'), (x.get('Type', ''), PH))
    en = ['Substep %s (%s)' % (s, st[0]), ty[0]]
    de = ['Teilschritt %s (%s)' % (s, st[1]), ty[1]]
    if x.get('Class'):
        r = DS_ROLE.get(x['Class'], (x['Class'], PH))
        en.append(r[0])
        de.append(r[1])
    for key, a, b in (
            ('isARedDragonArchfiend', 'if the attacked monster is in Defense Position', 'wenn das angegriffene Monster in Verteidigungsposition ist'),):
        if x.get(key):
            en.append(a)
            de.append(b)
    if x.get('isDestroyedByBattle') and x.get('isDestroyedByEffect'):
        en.append('when this card is destroyed by battle or by an effect')
        de.append('wenn diese Karte durch Kampf oder durch einen Effekt zerstört wird')
    elif x.get('isDestroyedByBattle'):
        en.append('when this card is destroyed by battle')
        de.append('wenn diese Karte durch Kampf zerstört wird')
    if x.get('mustAttackADefMon'):
        en.append('only if it attacks a Defense Position monster')
        de.append('nur wenn diese Karte ein Monster in Verteidigungsposition angreift')
    if x.get('andSendsItToTheGY'):
        en.append('only if it destroys a monster by battle and sends it to the GY; ' + DS_LEFT[0])
        de.append('nur wenn diese Karte ein Monster durch Kampf zerstört und es auf den Friedhof legt; ' + DS_LEFT[1])
    if x.get('doesntMatterIfSendsItToTheGY'):
        en.append('also if this card is no longer face-up on the field, as long as it destroyed a monster by battle')
        de.append('auch wenn diese Karte nicht mehr offen auf dem Spielfeld ist, solange sie ein Monster durch Kampf zerstört hat')
    if x.get('mustBeFaceUp'):
        en.append('not if either monster is face-down (Set monsters are only flipped face-up in substep 2)')
        de.append('nicht, wenn eines der beiden Monster verdeckt ist (gesetzte Monster werden erst in Teilschritt 2 offen gedreht)')
    if (x.get('Note') or '').startswith('Must remain on field'):
        en.append(DS_LEFT[0])
        de.append(DS_LEFT[1])
    en, de = ' · '.join(en), ' · '.join(de)
    if x.get('extraCondition'):
        en += '\n' + x['extraCondition']
        de += '\n' + (DS_EXTRA_DE[x['extraCondition']].format(de=de_name) if x['extraCondition'] in DS_EXTRA_DE else PH)
    return en, de


# ---------------------------------------------------------------- Vergleich
class Bericht:
    def __init__(self, seite):
        self.S = seite
        self.e = {'rulings': [], 'texte': [], 'faq': []}
        self.hinweise = []
        self.alt_behalten = set()  # Quellen, deren neuer Stand nicht uebernommen wird

    def add(self, kat, **kw):
        self.e[kat].append(kw)


FELD = {  # (Bereich, EN-Feld, DE-Feld, Aufteilung, Kategorie)
    'r': ('Card Rulings (edisonformat.com, Pre-UTW)', 'r', 'rDe', sp_html, 'rulings'),
    'er': ('Relevant Functional Errata (edisonformat.com)', 'er', 'erDe', sp_html, 'rulings'),
    'nr': ('Card Rulings (edisonformat.net, Revised/Post-UTW)', 'nr', 'nrDe', sp_lines, 'rulings'),
    'np': ('Edison-Accurate PSCT (edisonformat.net)', 'np', 'npDe', sp_lines, 'texte'),
    'ct': ('Card Text (edisonformat.com)', 'ct', 'x', sp_one, 'texte'),
}


def feld_aenderung(B, i, feld, old_src, new_src, quelle, url, karte_src):
    """Aenderung eines Textfelds einer Karte -> Eintrag mit EN- und DE-Stelle."""
    S = B.S
    bereich, fen, fde, sp, kat = FELD[feld]
    pe, pd = S.pe(i), S.pd(i)
    site_en, site_de = pe.get(fen, '') or '', pd.get(fde, '') or ''
    art = 'neu' if not (old_src or '').strip() else ('entfernt' if not (new_src or '').strip() else 'geändert')
    ent = {'art': art, 'bereich': bereich, 'quelle': quelle, 'url': url, 'karte_src': karte_src, 'idx': i,
           'feld_en': fen, 'feld_de': fde, 'alt_src': old_src, 'neu_src': new_src, 'hinweis': []}
    if i is None:
        ent['hinweis'].append('Diese Karte steht nicht in deinen Dateien (neue Karte oder neue Schreibweise?). Eintrag bitte von Hand anlegen.')
        ent['zeige_src'] = True
        B.add(kat, **ent)
        return
    if feld == 'ct':  # deutscher Kartentext ist der offizielle Konami-Text, keine Uebersetzung von "ct"
        if site_en and nz(site_en) != nz(old_src or ''):
            ent['hinweis'].append('Der Kartentext in deiner Datei stammt nicht von edisonformat.com oder weicht ab. Bitte vergleichen.')
        ent['en'] = {'alt': site_en, 'neu': new_src or ''}
        ent['de'] = None
        ent['hinweis'].append('Deutsch: Feld "x" in cards-de.js ist der offizielle deutsche Kartentext. Nur ändern, wenn sich auch der deutsche Wortlaut ändert.')
        B.add(kat, **ent)
        return
    if not site_en:
        if art != 'neu':
            ent['hinweis'].append(f'Das Feld "{fen}" gibt es bei dieser Karte in deinen Dateien nicht; es wird neu angelegt.')
        ent['en'] = {'alt': '', 'neu': new_src}
        ent['de'] = {'alt': site_de, 'neu': ph_only(sp, new_src) if not site_de else None}
        if site_de:
            ent['hinweis'].append(f'Deutsch: Feld "{fde}" ist schon gefüllt, obwohl "{fen}" fehlt. Bitte von Hand prüfen.')
        B.add(kat, **ent)
        return
    new_en, new_de, hin = rebuild(sp, old_src, new_src, site_en, site_de if site_de else None)
    ent['hinweis'] += hin
    if new_en is None:
        ent['zeige_src'] = True
    ent['en'] = {'alt': site_en, 'neu': new_en}
    if not site_de:
        ent['hinweis'].append(f'Deutsch: Feld "{fde}" fehlt bei dieser Karte; es wird neu angelegt.')
        new_de = ph_only(sp, new_en if new_en is not None else new_src)
    ent['de'] = {'alt': site_de, 'neu': new_de}
    B.add(kat, **ent)


def ohne_links(html):
    return re.sub(r'</?a\b[^>]*>', '', html or '')


def vergleich_com(B, alt, neu, nur_text=False):
    S = B.S
    gleich = (lambda a, b: ohne_links(a) == ohne_links(b)) if nur_text else (lambda a, b: a == b)

    def merged(lst):  # mehrere Abschnitte derselben Karte stehen auf der Seite mit <hr> verbunden
        m = {}
        for c in lst:
            i = S.find_com(c['name'])
            key = ('i', i) if i is not None else ('n', c['name'])
            x = m.setdefault(key, {'html': '', 'text': '', 'name': c['name'], 'pg': c['pg']})
            if c['text'] and not x['text']:
                x['text'] = c['text']
            if c['html']:
                x['html'] = (x['html'] + '<hr>' if x['html'] else '') + c['html']
        return m
    ma, mn = merged(alt), merged(neu)
    for key in sorted(set(ma) | set(mn), key=lambda k: (S.EN[k[1]]['name'] if k[0] == 'i' else k[1]).lower()):
        x0, x1 = ma.get(key, {}), mn.get(key, {})
        i = key[1] if key[0] == 'i' else None
        name = (x1 or x0)['name']
        url = COM + (x1 or x0)['pg']
        if not gleich(x0.get('html', ''), x1.get('html', '')):
            feld_aenderung(B, i, 'r', x0.get('html', ''), x1.get('html', ''), 'edisonformat.com', url, name)
        if x0.get('text', '') != x1.get('text', ''):
            feld_aenderung(B, i, 'ct', x0.get('text', ''), x1.get('text', ''), 'edisonformat.com', url, name)


def vergleich_errata(B, alt, neu, nur_text=False):
    S = B.S
    gleich = (lambda a, b: ohne_links(a) == ohne_links(b)) if nur_text else (lambda a, b: a == b)
    for key, url in (('relevant', COM + 'relevant-errata'), ('functional', FUNC_ERRATA)):
        a = {x['name']: x['html'] for x in alt.get(key, [])}
        n = {x['name']: x['html'] for x in neu.get(key, [])}
        for name in sorted(set(a) | set(n)):
            if gleich(a.get(name, ''), n.get(name, '')):
                continue
            nm = re.sub(r'\s*\(and all.*', '', name).strip()
            i = S.find_com(nm)
            if key == 'functional' and name in a and name in n and (i is None or not S.pe(i).get('er')):
                continue  # auf der Seite stehen Errata aus "Relevant Errata" (dazu Ancient Fairy Dragon)
            if key == 'functional' and name in a and name in n and nm != 'Ancient Fairy Dragon':
                continue  # Errata dieser Karte kommt auf der Seite aus "Relevant Errata"
            feld_aenderung(B, i, 'er', a.get(name, ''), n.get(name, ''), f'edisonformat.com ({key.capitalize()} Errata)', url, name)


def net_trans(p, r):  # so wurden PSCT/Rulings beim Bau der Seite uebernommen
    p, r = (p or '').strip(), (r or '').strip()
    if p.startswith('No updated'):
        p = ''
    if p.startswith('No rulings available'):
        p = 'No Edison-Accurate PSCT available for this card.'
    if r.startswith('No rulings'):
        r = ''
    return p, r


BANNAME = {'Forbidden': (0, 'Verboten'), 'Limited': (1, 'Limitiert'), 'Semi-Limited': (2, 'Semi-limitiert'), 'Illegal': (3, 'Nicht erlaubt')}


def vergleich_net(B, alt, neu):
    S = B.S
    ca = {str(c['id']): c for c in alt['cards']}
    cn = {str(c['id']): c for c in neu['cards']}
    ma, mn = alt['mika'], neu['mika']
    fehl = {x.split(':')[0] for x in neu.get('fehlend', []) + alt.get('fehlend', [])}
    url = 'https://edisonformat.net/'
    for cid in sorted(set(ca) | set(cn), key=lambda x: (cn.get(x) or ca.get(x)).get('Name', '').lower()):
        c0, c1 = ca.get(cid), cn.get(cid)
        name = (c1 or c0).get('Name', '')
        i = S.find_net(name)
        if i is None and c0 is not None:
            i = S.find_net(c0.get('Name', ''))
        if c0 is None:
            m = mn.get(cid, {})
            p, r = net_trans(m.get('psct'), m.get('rul'))
            B.add('texte', art='neu', bereich='Neue Karte auf edisonformat.net', quelle='edisonformat.net', url=url, karte_src=name,
                  idx=i, feld_en='', feld_de='', alt_src='', neu_src='PSCT: ' + p + ('\nRulings:\n' + r if r else ''),
                  hinweis=['Neue Karte in EdisonCards.json. Ob sie auf die Seite soll, entscheidest du; dafür braucht es einen neuen '
                           'Karteneintrag in cards-en.js und cards-de.js.'] + ([] if i is None else ['Eine Karte mit diesem Namen gibt es schon in deinen Dateien.']))
            continue
        if c1 is None:
            B.add('texte', art='entfernt', bereich='Karte von edisonformat.net entfernt', quelle='edisonformat.net', url=url,
                  karte_src=name, idx=i, feld_en='', feld_de='', alt_src=name, neu_src='',
                  hinweis=['Die Karte steht nicht mehr in EdisonCards.json. Ob sie auf deiner Seite bleibt, entscheidest du.'])
            continue
        if c0.get('Name') != c1.get('Name'):
            B.add('texte', art='geändert', bereich='Kartenname auf edisonformat.net', quelle='edisonformat.net', url=url, karte_src=name,
                  idx=i, feld_en='nn', feld_de='', alt_src=c0.get('Name'), neu_src=c1.get('Name'),
                  hinweis=['Neuer Name in der Quelle. Prüfen, ob "name"/"en" in cards-en.js angepasst werden soll.'])
        b0, b1 = c0.get('Banlist') or '', c1.get('Banlist') or ''
        if b0 != b1:
            vb = BANNAME.get(b1, (None, 'Unbeschränkt'))
            B.add('rulings', art='geändert', bereich='Bannliste (edisonformat.net)', quelle='edisonformat.net', url=url, karte_src=name,
                  idx=i, feld_en='b', feld_de='', alt_src=b0 or 'Unlimited', neu_src=b1 or 'Unlimited', ban=vb[0],
                  hinweis=[f'Neu: {b1 or "Unlimited"} = „{vb[1]}“. Feld "b": 0 Verboten, 1 Limitiert, 2 Semi-limitiert, 3 Nicht erlaubt; '
                           'bei Unbeschränkt die Zeile "b" löschen.'])
        if cid in fehl or cid not in ma or cid not in mn:
            continue
        p0, r0 = net_trans(ma[cid].get('psct'), ma[cid].get('rul'))
        p1, r1 = net_trans(mn[cid].get('psct'), mn[cid].get('rul'))
        if p0 != p1:
            feld_aenderung(B, i, 'np', p0, p1, 'edisonformat.net', url, name)
        if r0 != r1:
            feld_aenderung(B, i, 'nr', r0, r1, 'edisonformat.net', url, name)


def vergleich_substep(B, alt, neu):
    S = B.S

    def group(lst):
        g = {}
        for x in lst:
            n = (x.get('Name') or '').strip()
            if n:
                g.setdefault(DS_NAME_FIX.get(n, n), []).append(x)
        return g
    ga, gn = group(alt), group(neu)
    for name in sorted(set(ga) | set(gn), key=str.lower):
        if json.dumps(ga.get(name), sort_keys=True) == json.dumps(gn.get(name), sort_keys=True):
            continue
        i = S.find(name)
        de_name = S.de_name(i) or name
        en_l, de_l = [], []
        for x in gn.get(name, []):
            a, b = ds_lines(x, de_name)
            en_l.append(a)
            de_l.append(b)
        art = 'neu' if name not in ga else ('entfernt' if name not in gn else 'geändert')
        h = []
        if any(PH in x for x in de_l):
            h.append('Neue Angabe ohne deutsche Fassung: bitte den Platzhalter übersetzen.')
        B.add('rulings', art=art, bereich='Damage Step (edisonformat.net, Substep Triggers)', quelle='edisonformat.net',
              url='https://edisonformat.net/rules/compendium/', karte_src=name, idx=i, feld_en='ds', feld_de='dsDe', liste=True,
              en={'alt': S.pe(i).get('ds'), 'neu': en_l or None}, de={'alt': S.pd(i).get('dsDe'), 'neu': de_l or None},
              alt_src='', neu_src='', hinweis=h)


def _overlap(t, pe):
    w = set(re.findall(r'[a-z]{3,}', t.lower()))
    best = 0
    for f in ('r', 'nr'):
        for part in re.split(r'</li>|\n', pe.get(f, '') or ''):
            w2 = set(re.findall(r'[a-z]{3,}', nz(part).lower()))
            if w and w2:
                best = max(best, len(w & w2) / len(w))
    return best


def vergleich_yrf(B, alt, neu):
    """Auf der Seite stehen nur ygoretroformat-Rulings, die bei .com/.net/FAQ fehlen (Feld "y"). Zuordnung ueber den Text."""
    S = B.S
    a = {x['id']: x for x in alt if x['id']}
    n = {x['id']: x for x in neu if x['id']}
    per_card = {}
    for rid in sorted(set(a) | set(n)):
        x0, x1 = a.get(rid), n.get(rid)
        if x0 and x1 and x0['en'] == x1['en'] and x0['c'] == x1['c']:
            continue
        name = (x1 or x0)['c']
        i = S.find(name)
        y_en = [r[0] for r in S.pe(i).get('y', [])]
        if x0 is not None and x0['en'] not in y_en:
            continue  # stand nicht auf der Seite (schon bei .com/.net/FAQ enthalten oder bewusst weggelassen)
        per_card.setdefault((name, i), []).append((rid, x0, x1))
    for (name, i), lst in sorted(per_card.items(), key=lambda kv: kv[0][0].lower()):
        pe, pd = S.pe(i), S.pd(i)
        y_en = [r[0] for r in pe.get('y', [])]
        y_de = list(pd.get('yDe', []))
        if len(y_de) != len(y_en):
            y_de = (y_de + [''] * len(y_en))[:len(y_en)]
        new_en, new_de = list(y_en), list(y_de)
        hin, art = [], set()
        for rid, x0, x1 in lst:
            pos = y_en.index(x0['en']) if x0 is not None else None
            if x1 is None:
                art.add('entfernt')
                new_en[pos] = new_de[pos] = None
            elif x0 is None:
                art.add('neu')
                new_en.append(x1['en'])
                new_de.append(PH)
                ov = _overlap(x1['en'], pe)
                if ov >= 0.35:
                    hin.append(f'Das neue Ruling „{x1["en"][:60]}…“ ähnelt zu {ov:.0%} einem Ruling, das schon bei .com/.net steht. '
                               'Vor dem Einfügen prüfen, ob es doppelt wäre.')
            else:
                art.add('geändert')
                new_en[pos] = x1['en']
                new_de[pos] = PH
        new_en = [x for x in new_en if x is not None]
        new_de = [x for x in new_de if x is not None]
        url = (lst[0][2] or lst[0][1])['url']
        if y_en and not new_en and i is not None:
            hin.append('Danach hat die Karte keine ygoretroformat-Rulings mehr: in cards-en.js auch die Zeile "yu" löschen.')
        if not y_en and new_en and i is not None:
            hin.append(f'Die Karte hat noch keine ygoretroformat-Rulings: in cards-en.js zusätzlich die Zeile "yu": "{url}", anlegen.')
        B.add('rulings', art=art.pop() if len(art) == 1 else 'geändert', bereich='Rulings ygoretroformat.com', quelle='ygoretroformat.com',
              url=url, karte_src=name, idx=i, feld_en='y', feld_de='yDe', liste=True,
              en={'alt': pe.get('y'), 'neu': [[x, ''] for x in new_en] or None}, de={'alt': pd.get('yDe'), 'neu': new_de or None},
              alt_src='', neu_src='', hinweis=hin)


def vergleich_faq(B, alt, neu):
    S = B.S
    a = {x['id']: x for x in alt}
    n = {x['id']: x for x in neu}
    order = [x['id'] for x in neu]
    MAP = (('question', 'q', 'qd'), ('scene', 's', 'sd'), ('answer', 'a', 'ad'))
    url = 'https://edisonrulings.org/'
    for fid in sorted(set(a) | set(n), key=lambda k: (int(re.sub(r'\D', '', k) or 0), k)):
        x0, x1 = a.get(fid), n.get(fid)
        if x0 == x1:
            continue
        on_site = fid in S.fe_by
        if x1 is None:
            if on_site:
                B.add('faq', art='entfernt', bereich='FAQ (edisonrulings.org)', quelle='edisonrulings.org', url=url, faq=fid,
                      karte_src=', '.join(x0.get('cards') or []) or 'Allgemeine FAQ', hinweis=[])
            continue
        if x0 is None:
            it = {'i': fid, 'c': x1.get('cards') or [], 't': x1.get('tagIds') or [], 'q': x1.get('question', ''),
                  's': x1.get('scene') or '', 'a': x1.get('answer', '')}
            if x1.get('verified'):
                it['v'] = 1
            dit = {'i': fid, 'qd': PH, 'sd': PH if it['s'] else '', 'ad': PH}
            prev = next((k for k in order[:order.index(fid)][::-1] if k in S.fe_ln), None)
            h = []
            fehlt = [c for c in it['c'] if S.find(c) is None]
            if fehlt:
                h.append('Karte(n) nicht in deinen Dateien: ' + ', '.join(fehlt) + '. Die FAQ erscheint trotzdem unter „FAQ“.')
            noslug = [c for c in it['c'] if c not in (S.FE.get('slug') or {})]
            if noslug:
                h.append('Für ' + ', '.join(noslug) + ' fehlt der Eintrag in "slug" (faq-en.js, Zeile mit "slug"). Ohne ihn fehlt nur der Link zur Karte auf edisonrulings.org.')
            B.add('faq', art='neu', bereich='FAQ (edisonrulings.org)', quelle='edisonrulings.org', url=url, faq=fid, prev=prev,
                  karte_src=', '.join(it['c']) or 'Allgemeine FAQ', zeile_en=it, zeile_de=dit, hinweis=h)
            continue
        if not on_site:
            continue  # bewusst entfernt (FAQ zu Karten, die nicht auf der Seite sind)
        se, sd = S.fe_by[fid], S.fd_by.get(fid, {})
        felder = []
        for src, fe, fd in MAP:
            v0, v1 = x0.get(src) or '', x1.get(src) or ''
            if v0 == v1:
                continue
            cur = se.get(fe, '') or ''
            hin = '' if cur == v0 else 'Der Text in deiner Datei weicht vom alten Quelltext ab (eigene Korrektur?). Bitte gegenlesen.'
            felder.append({'en': fe, 'de': fd, 'alt': cur, 'neu': v1, 'de_alt': sd.get(fd, ''), 'hin': hin})
        for src, fe in (('cards', 'c'), ('tagIds', 't')):
            v0, v1 = x0.get(src) or [], x1.get(src) or []
            if v0 != v1:
                felder.append({'en': fe, 'de': None, 'alt': se.get(fe), 'neu': v1, 'liste': True,
                               'hin': '' if se.get(fe) == v0 else 'Auf der Seite stehen hier andere Werte als in der alten Quelle. Bitte von Hand prüfen.'})
        if bool(x0.get('verified')) != bool(x1.get('verified')):
            felder.append({'en': 'v', 'de': None, 'alt': se.get('v'), 'neu': 1 if x1.get('verified') else None, 'flag': True, 'hin': ''})
        if felder:
            B.add('faq', art='geändert', bereich='FAQ (edisonrulings.org)', quelle='edisonrulings.org', url=url, faq=fid,
                  karte_src=', '.join(x1.get('cards') or []) or 'Allgemeine FAQ', felder=felder, hinweis=[])


def _blocks(html):
    import html as H
    t = re.sub(r'(?i)<br\s*/?>', '\n', html or '')
    t = re.sub(r'(?i)</(p|li|h\d|div|tr|blockquote)>', '\n', t)
    t = re.sub(r'<[^>]+>', '', t)
    return [re.sub(r'\s+', ' ', H.unescape(x)).strip() for x in t.split('\n') if x.strip()]


def vergleich_rules(B, alt, neu, tags_a, tags_n):
    a = {t.get('slug'): t for t in alt.get('topics', [])}
    n = {t.get('slug'): t for t in neu.get('topics', [])}
    for slug in sorted(set(a) | set(n)):
        t0, t1 = a.get(slug), n.get(slug)
        if json.dumps(t0, sort_keys=True) == json.dumps(t1, sort_keys=True):
            continue
        b0, b1 = _blocks((t0 or {}).get('html', '')), _blocks((t1 or {}).get('html', ''))
        diff = [(b0[i1:i2], b1[j1:j2]) for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, b0, b1, autojunk=False).get_opcodes() if tag != 'equal']
        if t0 and t1 and t0.get('title') != t1.get('title'):
            diff.insert(0, (['Titel: ' + t0.get('title', '')], ['Titel: ' + t1.get('title', '')]))
        if not diff:
            continue  # nur Metadaten geaendert
        art = 'neu' if t0 is None else ('entfernt' if t1 is None else 'geändert')
        B.add('faq', art=art, bereich='Regelthema (edisonrulings.org)', quelle='edisonrulings.org',
              url=(t1 or t0).get('source_url') or 'https://edisonrulings.org/', karte_src=(t1 or t0).get('title', slug), regel=slug, bloecke=diff,
              hinweis=['Regelthemen stehen in faq-en.js (EDRULES, Feld "h" = HTML) und faq-de.js (EDRULES_DE, Feld "hd"). Links auf Karten '
                       'sind dort als <a class=\\"rc\\" data-n=\\"Kartenname\\"> geschrieben. Den Absatz bitte von Hand anpassen.'])
    if json.dumps(tags_a, sort_keys=True) != json.dumps(tags_n, sort_keys=True):
        B.hinweise.append('Die FAQ-Themenliste auf edisonrulings.org hat sich geändert. Neue Themen brauchen einen Eintrag in "tags" '
                          '(faq-en.js und faq-de.js, Zeile mit "tags").')


def net_luecken_fuellen(d_alt, d_neu):
    """Karten, die bei mikaRulings diesmal nicht abrufbar waren, behalten im neuen Stand ihren alten Wert.
    Sonst fehlten sie im gespeicherten Stand, und eine Aenderung in dieser Zeit wuerde nie gemeldet
    (Code-Pruefung 22.12.2026, Fund 5). Gibt die Zahl der uebernommenen Karten zurueck."""
    A, N = lade(d_alt, 'net'), lade(d_neu, 'net')
    if not A or not N or not N.get('fehlend'):
        return 0
    rest, n = [], 0
    for x in N['fehlend']:
        cid = x.split(':')[0]
        if cid in A.get('mika', {}) and cid not in N['mika']:
            N['mika'][cid] = A['mika'][cid]
            n += 1
        else:
            rest.append(x)
    if n:
        N['mika'] = dict(sorted(N['mika'].items()))
        N['fehlend'] = rest
        speichere(d_neu, 'net', N)
    return n


def vergleich(d_alt, d_neu, S):
    B = Bericht(S)
    ma = json.load(open(d_alt + 'meta.json', encoding='utf-8'))
    mn = json.load(open(d_neu + 'meta.json', encoding='utf-8'))
    for k in TEILE:
        if k in mn.get('fehler', {}):
            B.hinweise.append(f'Quelle „{k}“ war diesmal nicht erreichbar: {mn["fehler"][k][:200]}')
            B.alt_behalten.add(k)
            continue
        A, N = lade(d_alt, k), lade(d_neu, k)
        if A is None or N is None:
            continue  # neu dazugekommen: wird ab jetzt verglichen
        ca, cn = ma.get('anzahl', {}).get(k), mn.get('anzahl', {}).get(k)
        if ca and cn is not None and cn < ca * 0.8:
            B.hinweise.append(f'Quelle „{k}“ liefert nur {cn} statt {ca} Einträge (Umbau der Quellseite?). Nicht ausgewertet, '
                              'der alte Stand bleibt gespeichert. Das Prüfskript muss eventuell angepasst werden.')
            B.alt_behalten.add(k)
            continue
        # alter Stand mit aelteren Link-Regeln (vor 23.12.2026 nur https-Links): einmal nur den Text vergleichen, sonst
        # erschiene jede Karte mit http- oder /home/-Link als Aenderung; der neue Stand wird danach gespeichert
        nur_text = ma.get('links', {}).get(k, 1) != mn.get('links', {}).get(k, 1)
        if k == 'com':
            vergleich_com(B, A, N, nur_text)
        elif k == 'errata':
            vergleich_errata(B, A, N, nur_text)
        elif k == 'net':
            vergleich_net(B, A, N)
            neu_fehl = {x.split(':')[0] for x in N.get('fehlend', [])} - {x.split(':')[0] for x in A.get('fehlend', [])}
            if neu_fehl:
                B.hinweise.append(f'edisonformat.net: {len(neu_fehl)} Karten waren diesmal nicht abrufbar und wurden nicht verglichen.')
        elif k == 'substep':
            vergleich_substep(B, A, N)
        elif k == 'faq':
            vergleich_faq(B, A, N)
        elif k == 'rules':
            vergleich_rules(B, A, N, lade(d_alt, 'tags'), lade(d_neu, 'tags'))
        elif k == 'yrf':
            vergleich_yrf(B, A, N)
    return B


# ---------------------------------------------------------------- Textdateien
KOPF = {
    'rulings': ('RULINGS', 'Card Rulings edisonformat.com und edisonformat.net, Errata, ygoretroformat, Damage Step, Bannliste'),
    'texte': ('EFFEKTTEXTE', 'Kartentext edisonformat.com (Feld "ct") und Edison-Accurate PSCT edisonformat.net (Feld "np"), neue/entfernte Karten'),
    'faq': ('FAQ', 'FAQ / Card Interactions und Regelthemen von edisonrulings.org'),
}
ART = {'neu': 'NEU', 'geändert': 'GEÄNDERT', 'entfernt': 'ENTFERNT'}
LINIE = '=' * 78


def _wrap(label, text):
    pad = ' ' * len(label)
    return label + ('\n' + pad).join(('' if text is None else str(text)).split('\n'))


def _list_block(key, val, indent):
    return indent + json.dumps(key, ensure_ascii=False) + ': ' + json.dumps(val, ensure_ascii=False, indent='\t').replace('\n', '\n' + indent)


def _einfuegen(lines, anker, was):
    """Anweisung zum Einfuegen nach Zeile anker; endet diese ohne Komma (letztes Feld), erst dort ein Komma setzen."""
    if lines[anker - 1].rstrip().endswith(','):
        return f'So geht es: direkt nach Zeile {anker} {was} einfügen.', ','
    return f'So geht es: ans Ende von Zeile {anker} ein Komma setzen, dann direkt danach {was} einfügen (ohne Komma am Ende).', ''


def _anker(cl, lang_key):
    """Zeile, nach der ein neues Feld eingefuegt wird (erstes Feld der Karte), und deren Einrueckung."""
    if cl['f']:
        k = lang_key if lang_key in cl['f'] else next(iter(cl['f']))
        return cl['f'][k][1]
    return None


def _sprache(S, lang, ent, out):
    i = ent['idx']
    datei = 'data/js/cards-en.js' if lang == 'en' else 'data/js/cards-de.js'
    L = S.en_l if lang == 'en' else S.de_l
    lines = S.en_lines if lang == 'en' else S.de_lines
    feld = ent['feld_en'] if lang == 'en' else ent['feld_de']
    val = ent.get(lang) or {}
    alt, neu = val.get('alt'), val.get('neu')
    out.append('ENGLISCH' if lang == 'en' else 'DEUTSCH')
    out.append(f'Datei:  {datei}')
    cl = L[i]
    fl = cl['f'].get(feld)
    name = json.dumps(S.EN[i]['name'], ensure_ascii=False)
    ind = re.match(r'\s*', lines[fl[0] - 1]).group(0) if fl else (re.match(r'\s*', lines[next(iter(cl['f'].values()))[0] - 1]).group(0) if cl['f'] else '\t\t\t')
    if fl:
        zeile = f'Zeile {fl[0]}' if fl[0] == fl[1] else f'Zeilen {fl[0]}–{fl[1]}'
        out.append(f'Suche:  "name": {name}  →  Feld "{feld}"  ({zeile})')
    else:
        out.append(f'Suche:  "name": {name}  (Zeile {cl["name"]})  →  Feld "{feld}" gibt es noch nicht')
    anker = _anker(cl, 'en' if lang == 'en' else 'de')
    if cl.get('leer') or (not fl and anker is None):
        out.append(f'So geht es: Bei dieser Karte ist "page" leer. Feld "{feld}" bitte von Hand im page-Block anlegen.')
        if neu:
            out.append(_wrap('NEU:    ', _list_block(feld, neu, '') if ent.get('liste') else json.dumps(feld) + ': ' + json.dumps(neu, ensure_ascii=False)))
        return
    if ent.get('liste'):  # ganze Liste ersetzen (y, yDe, ds, dsDe)
        if fl and neu:
            out.append(f'So geht es: Zeilen {fl[0]}–{fl[1]} markieren und durch den Block unter NEU ersetzen.')
            out.append(_wrap('ALT:    ', '\n'.join(lines[fl[0] - 1:fl[1]])))
            out.append(_wrap('NEU:    ', _list_block(feld, neu, ind) + (',' if lines[fl[1] - 1].rstrip().endswith(',') else '')))
        elif fl and not neu:
            out.append(f'So geht es: Zeilen {fl[0]}–{fl[1]} löschen. Endet die Zeile davor dann mit einem Komma und folgt kein Feld mehr, '
                       'dieses Komma entfernen.')
            out.append(_wrap('ALT:    ', '\n'.join(lines[fl[0] - 1:fl[1]])))
        elif neu:
            how, komma = _einfuegen(lines, anker, 'diese neuen Zeilen')
            out.append(how)
            out.append(_wrap('NEU:    ', _list_block(feld, neu, ind) + komma))
        return
    if neu is None:
        out.append(_wrap('JETZT:  ', esc(alt or '')))
        out.append('NEU:    (bitte von Hand anpassen, siehe Hinweis)')
        return
    if not alt:
        how, komma = _einfuegen(lines, anker, 'diese neue Zeile')
        out.append(how)
        out.append(_wrap('NEU:    ', ind + json.dumps(feld) + ': ' + json.dumps(neu, ensure_ascii=False) + komma))
        return
    if not neu:
        out.append(f'So geht es: Zeile {fl[0]} löschen. War es die letzte Feldzeile der Karte, beim Feld davor das Komma am Zeilenende entfernen.')
        out.append(_wrap('ALT:    ', lines[fl[0] - 1]))
        return
    s_old, s_new = snippet(alt, neu, lines[fl[0] - 1])
    out.append('So geht es: in dieser Zeile den Text unter ALT suchen und durch NEU ersetzen.')
    out.append(_wrap('ALT:    ', s_old))
    out.append(_wrap('NEU:    ', s_new))


def _karte(S, ent):
    i = ent.get('idx')
    de = S.de_name(i) if i is not None else ''
    en = S.EN[i]['name'] if i is not None else ent.get('karte_src', '')
    return en + (f' / {de}' if de and de != en else '')


def txt_card(S, n, ent):
    out = [LINIE, f'{n}) {ART.get(ent["art"], ent["art"].upper())} · {ent["bereich"]}', f'Karte:  {_karte(S, ent)}', f'Quelle: {ent["url"]}', '']
    i = ent.get('idx')
    if ent['feld_en'] == 'b':
        out.append(f'Quelle: vorher {ent["alt_src"]}, jetzt {ent["neu_src"]}')
        out.append('')
        out.append('ENGLISCH (nur hier; cards-de.js hat kein Bannlisten-Feld)')
        out.append('Datei:  data/js/cards-en.js')
        if i is None:
            out.append('Suche:  (Karte nicht in deinen Dateien)')
        else:
            cl = S.en_l[i]
            fl = cl['f'].get('b')
            nm = json.dumps(S.EN[i]['name'], ensure_ascii=False)
            ind = re.match(r'\s*', S.en_lines[next(iter(cl['f'].values()))[0] - 1]).group(0) if cl['f'] else '\t\t\t'
            if fl:
                out.append(f'Suche:  "name": {nm}  →  Feld "b"  (Zeile {fl[0]})')
                out.append('ALT:    ' + S.en_lines[fl[0] - 1].strip())
                if ent['ban'] is None:
                    out.append(f'So geht es: Zeile {fl[0]} löschen (war es die letzte Feldzeile, beim Feld davor das Komma am Zeilenende entfernen).')
                else:
                    out.append('So geht es: in dieser Zeile die Zahl ersetzen.')
                    out.append(f'NEU:    "b": {ent["ban"]}' + (',' if S.en_lines[fl[0] - 1].rstrip().endswith(',') else ''))
            elif ent['ban'] is not None:
                out.append(f'Suche:  "name": {nm}  →  Feld "b" gibt es noch nicht')
                how, komma = _einfuegen(S.en_lines, _anker(cl, 'en'), 'diese neue Zeile')
                out.append(how)
                out.append(f'NEU:    {ind}"b": {ent["ban"]}{komma}')
    elif not ent['feld_en'] or ent['feld_en'] == 'nn':  # neue/entfernte Karte, neuer Name
        out.append(_wrap('ALT:    ', ent.get('alt_src') or '–'))
        out.append(_wrap('NEU:    ', ent.get('neu_src') or '–'))
    elif i is None:
        out.append('Quelle vorher (Englisch, so wie in der Datei geschrieben):')
        out.append(_wrap('ALT:    ', esc(ent.get('alt_src') or '') or '–'))
        out.append(_wrap('NEU:    ', esc(ent.get('neu_src') or '') or '–'))
    else:
        _sprache(S, 'en', ent, out)
        out.append('')
        if ent.get('de') is not None:
            _sprache(S, 'de', ent, out)
        if ent.get('zeige_src'):
            out.append('')
            out.append('Quelle vorher/jetzt (Englisch, so wie in der Datei geschrieben):')
            out.append(_wrap('ALT:    ', esc(ent.get('alt_src') or '') or '–'))
            out.append(_wrap('NEU:    ', esc(ent.get('neu_src') or '') or '–'))
    for h in ent.get('hinweis') or []:
        out.append('Hinweis: ' + h)
    return out


def txt_faq(S, n, ent):
    out = [LINIE, f'{n}) {ART[ent["art"]]} · {ent["bereich"]}']
    if 'regel' in ent:
        out += [f'Thema:  {ent["karte_src"]}  (id "{ent["regel"]}")', f'Quelle: {ent["url"]}', '']
        for lang, ln, var, f in (('ENGLISCH', S.re_ln.get(ent['regel']), 'faq-en.js', 'h'), ('DEUTSCH', S.rd_ln.get(ent['regel']), 'faq-de.js', 'hd')):
            out.append(f'{lang}: Datei data/js/{var}, Suche "id": "{ent["regel"]}"' + (f' (Zeile {ln}), Feld "{f}"' if ln else ' (Thema gibt es noch nicht)'))
        out.append('')
        for k, (a, b) in enumerate(ent['bloecke'], 1):
            out.append(f'Absatz {k}')
            out.append(_wrap('  ALT (EN): ', '\n'.join(a) or '–'))
            out.append(_wrap('  NEU (EN): ', '\n'.join(b) or '–'))
            out.append('  NEU (DE): ' + PH)
        for h in ent['hinweis']:
            out.append('Hinweis: ' + h)
        return out
    out += [f'FAQ:    "i": "{ent["faq"]}"  ·  Karten: {ent["karte_src"]}', f'Quelle: {ent["url"]}', '']
    fid = ent['faq']
    if ent['art'] == 'entfernt':
        for lang, ln, var, lines in (('ENGLISCH', S.fe_ln.get(fid), 'faq-en.js', S.fe_lines), ('DEUTSCH', S.fd_ln.get(fid), 'faq-de.js', S.fd_lines)):
            out.append(lang)
            out.append(f'Datei:  data/js/{var}')
            if not ln:
                out.append('Suche:  (FAQ nicht in dieser Datei)')
                out.append('')
                continue
            out.append(f'Suche:  {{"i": "{fid}",  (Zeile {ln})')
            out.append(f'So geht es: Zeile {ln} löschen. War es die letzte FAQ-Zeile vor "]", das Komma am Ende der Zeile davor entfernen.')
            out.append(_wrap('ALT:    ', lines[ln - 1]))
            out.append('')
        out.pop()
    elif ent['art'] == 'neu':
        prev = ent.get('prev')
        for lang, var, obj, lnmap, items_line, lines in (
                ('ENGLISCH', 'faq-en.js', ent['zeile_en'], S.fe_ln, S.faq_items_line, S.fe_lines),
                ('DEUTSCH', 'faq-de.js', ent['zeile_de'], S.fd_ln, S.faqd_items_line, S.fd_lines)):
            out.append(lang)
            out.append(f'Datei:  data/js/{var}')
            if prev and prev in lnmap:
                ln = lnmap[prev]
                last = not lines[ln - 1].rstrip().endswith(',')
                out.append(f'Suche:  {{"i": "{prev}",  (Zeile {ln})')
                if last:
                    out.append(f'So geht es: ans Ende von Zeile {ln} ein Komma setzen, dann direkt danach diese neue Zeile einfügen (ohne Komma am Ende).')
                else:
                    out.append(f'So geht es: direkt nach Zeile {ln} diese neue Zeile einfügen.')
                out.append(_wrap('NEU:    ', json.dumps(obj, ensure_ascii=False) + ('' if last else ',')))
            else:
                out.append(f'Suche:  "items":[  (Zeile {items_line})')
                out.append(f'So geht es: direkt nach Zeile {items_line} diese neue Zeile einfügen.')
                out.append(_wrap('NEU:    ', json.dumps(obj, ensure_ascii=False) + ','))
            if lang == 'DEUTSCH':
                out.append('        (qd = Frage, sd = Situation, ad = Antwort)')
            out.append('')
        out.pop()
    else:
        for f in ent['felder']:
            ln = S.fe_ln.get(fid)
            line = S.fe_lines[ln - 1]
            out.append(f'Feld "{f["en"]}"' + (f' / "{f["de"]}"' if f.get('de') else ''))
            out.append('ENGLISCH')
            out.append('Datei:  data/js/faq-en.js')
            out.append(f'Suche:  {{"i": "{fid}",  (Zeile {ln})  →  Feld "{f["en"]}"')
            if f.get('liste') or f.get('flag'):
                a = json.dumps(f['alt'], ensure_ascii=False) if f['alt'] is not None else '(fehlt)'
                b = json.dumps(f['neu'], ensure_ascii=False) if f['neu'] is not None else '(Feld entfernen)'
                out.append('So geht es: in dieser Zeile den Wert des Felds ersetzen.' if f['alt'] is not None else
                           'So geht es: das Feld am Ende der Zeile vor "}" ergänzen (mit Komma davor).')
                out.append(f'ALT:    "{f["en"]}": {a}')
                out.append(f'NEU:    "{f["en"]}": {b}')
            elif not f['alt']:
                out.append(f'So geht es: Feld "{f["en"]}" ist leer, den neuen Text zwischen die beiden Anführungszeichen setzen.')
                out.append(_wrap('NEU:    ', esc(f['neu'])))
            else:
                s_old, s_new = snippet(f['alt'], f['neu'], line)
                out.append('So geht es: in dieser Zeile den Text unter ALT suchen und durch NEU ersetzen.')
                out.append(_wrap('ALT:    ', s_old))
                out.append(_wrap('NEU:    ', s_new))
            if f.get('hin'):
                out.append('Hinweis: ' + f['hin'])
            if f.get('de'):
                lnd = S.fd_ln.get(fid)
                out.append('DEUTSCH')
                out.append('Datei:  data/js/faq-de.js')
                out.append(f'Suche:  {{"i": "{fid}",  (Zeile {lnd})  →  Feld "{f["de"]}"')
                out.append('So geht es: den deutschen Text dieses Felds neu schreiben (alles zwischen den Anführungszeichen nach "' + f['de'] + '": ).')
                out.append(_wrap('JETZT:  ', esc(f['de_alt'])))
                out.append('NEU:    ' + PH)
            out.append('')
        if out and out[-1] == '':
            out.pop()
    for h in ent['hinweis']:
        out.append('Hinweis: ' + h)
    return out


def schreibe_txt(B, ziel, datum):
    os.makedirs(ziel, exist_ok=True)
    S = B.S
    files = {}
    for kat in ('rulings', 'texte', 'faq'):
        ents = B.e[kat]
        if not ents:
            continue
        titel, umfang = KOPF[kat]
        n_art = {a: sum(1 for e in ents if e['art'] == a) for a in ART}
        out = [f'EDISON-SEITE · ÄNDERUNGEN {titel} · Prüfung vom {datum}',
               f'Umfang: {umfang}',
               f'{len(ents)} Einträge: ' + ', '.join(f'{v} {k}' for k, v in n_art.items() if v),
               '',
               'So liest du die Einträge:',
               '- Jeder Eintrag steht zweimal da: ENGLISCH (cards-en.js bzw. faq-en.js) und DEUTSCH (cards-de.js bzw. faq-de.js).',
               '- "Suche" nennt Karte bzw. FAQ, Feld und Zeile in deinen Dateien in data/js/ (Stand bei dieser Prüfung).',
               '- ALT und NEU stehen so da, wie sie in der Datei geschrieben sind: \\" ist ein Anführungszeichen, \\n ein Zeilenumbruch.',
               f'- Beim Deutschen steht an der neuen Stelle {PH}. Dort trägst du deine Übersetzung ein.',
               '  Gerade Anführungszeichen im deutschen Text als \\" schreiben, deutsche „ “ gehen direkt.',
               '- Am besten von unten nach oben abarbeiten, dann stimmen die Zeilennummern weiter oben noch.',
               '- Diese Datei wird erst bei der nächsten Prüfung mit Änderungen in diesem Bereich ersetzt. Frühere Fassungen',
               '  öffnest du über den Link im Issue „Ruling-Änderungen vom …“ der jeweiligen Woche.',
               '']
        if B.hinweise:
            out += ['Hinweise zu dieser Prüfung:'] + ['- ' + h for h in B.hinweise] + ['']
        for k, ent in enumerate(ents, 1):
            out += (txt_faq(S, k, ent) if kat == 'faq' else txt_card(S, k, ent))
            out.append('')
        out.append(LINIE)
        out.append('Ende der Datei.')
        with open(ziel + DATEI[kat], 'w', encoding='utf-8', newline='\r\n') as f:
            f.write('\n'.join(out) + '\n')
        files[kat] = ziel + DATEI[kat]
    return files


# ---------------------------------------------------------------- Ablaeufe
def protokoll(zeile):
    p = P['stand'] + 'protokoll.txt'
    old = open(p, encoding='utf-8').read().splitlines() if os.path.exists(p) else []
    old = (old + [zeile])[-300:]
    with open(p, 'w', encoding='utf-8') as f:
        f.write('\n'.join(old) + '\n')


def github_ausgabe(titel, text):
    """Zusammenfassung auf der Seite des Laufs (GitHub) und Text fuer das Issue."""
    s = os.environ.get('GITHUB_STEP_SUMMARY')
    if s:
        with open(s, 'a', encoding='utf-8') as f:
            f.write('## ' + titel + '\n\n' + text + '\n')


def woche(issue_datei=None):
    t = heute()
    datum = t.strftime('%d.%m.%Y')
    os.makedirs(P['stand'], exist_ok=True)
    try:
        S = Seite()
    except DateiFehler as e:
        msg = f'Die Prüfung konnte deine Dateien nicht lesen: {e}'
        print(msg)
        protokoll(f'{t:%Y-%m-%d %H:%M}  FEHLER Dateien: {e}')
        github_ausgabe('Prüfung abgebrochen', msg)
        if issue_datei:
            open(issue_datei, 'w', encoding='utf-8').write(f'Ruling-Prüfung vom {datum}: Datei-Fehler\n\n{msg}\n\nBitte die genannte Stelle '
                                                           'korrigieren. Die Quellen werden nächste Woche wieder geprüft.\n')
        return 1
    if not os.path.exists(P['stand'] + 'meta.json'):  # erster Lauf: Ausgangspunkt speichern
        meta = abruf(P['stand'])
        ok = not meta['fehler']
        msg = ('Ausgangspunkt gespeichert. Ab jetzt wird jede Woche mit diesem Stand verglichen.' if ok else
               'Ausgangspunkt gespeichert, aber nicht alle Quellen waren erreichbar: ' + ', '.join(meta['fehler']) +
               '. Die fehlenden werden beim nächsten Lauf nachgeholt.')
        print(msg)
        protokoll(f'{t:%Y-%m-%d %H:%M}  Ausgangspunkt  {json.dumps(meta["anzahl"], sort_keys=True)}  fehler={sorted(meta["fehler"])}')
        github_ausgabe('Erster Lauf', msg)
        return 0 if ok else 1
    tmp = tempfile.mkdtemp(prefix='rulings-') + os.sep
    try:
        meta_neu = abruf(tmp)
        B = vergleich(P['stand'], tmp, S)
        anzahl = {k: len(v) for k, v in B.e.items()}
        files = {}
        if any(anzahl.values()):
            # Nur die Dateien der Bereiche mit neuen Aenderungen werden ersetzt; die anderen bleiben mit ihren noch
            # offenen Eintraegen liegen (Code-Pruefung 22.12.2026, Fund 3). Fruehere Fassungen: Link im Issue der Woche.
            files = schreibe_txt(B, P['upd'], datum)
        if 'net' not in B.alt_behalten and os.path.exists(tmp + 'net.json.gz'):
            n = net_luecken_fuellen(P['stand'], tmp)
            if n:
                meta_neu['anzahl']['net'] = _count('net', lade(tmp, 'net'))
        # neuen Stand uebernehmen (unveraenderte Quellen ergeben dieselben Bytes)
        meta_alt = json.load(open(P['stand'] + 'meta.json', encoding='utf-8'))
        meta = {'zeit': meta_neu['zeit'], 'anzahl': dict(meta_alt.get('anzahl', {})), 'fehler': {}}
        for k in TEILE:
            if k in B.alt_behalten or not os.path.exists(tmp + k + '.json.gz'):
                if not os.path.exists(P['stand'] + k + '.json.gz') and k in meta_neu['fehler']:
                    meta['fehler'][k] = meta_neu['fehler'][k]
                continue
            shutil.copyfile(tmp + k + '.json.gz', P['stand'] + k + '.json.gz')
            meta['anzahl'][k] = meta_neu['anzahl'].get(k)
        json.dump(meta, open(P['stand'] + 'meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    namen = {'rulings': 'Rulings', 'texte': 'Effekttexte', 'faq': 'FAQ'}
    protokoll(f'{t:%Y-%m-%d %H:%M}  ' + ', '.join(f'{namen[k]} {v}' for k, v in anzahl.items()) +
              (f'  fehler={sorted(meta_neu["fehler"])}' if meta_neu['fehler'] else '') +
              (f'  platzhalter={S.platzhalter}' if S.platzhalter else ''))
    zeilen = []
    base = ''
    if os.environ.get('GITHUB_REPOSITORY'):
        base = f'{os.environ.get("GITHUB_SERVER_URL", "https://github.com")}/{os.environ["GITHUB_REPOSITORY"]}/blob/{os.environ.get("GITHUB_REF_NAME", "main")}/'
    for k, v in anzahl.items():
        if v:
            rel = 'data/update/' + DATEI[k]
            zeilen.append(f'- {namen[k]}: {v} → [{rel}]({base + rel})' if base else f'- {namen[k]}: {v} → {rel}')
    hin = list(B.hinweise)
    if S.platzhalter:
        hin.append(f'In deinen Dateien in data/js/ steht noch {S.platzhalter}-mal {PH}. Diese Stellen sind noch nicht übersetzt.')
    if any(anzahl.values()):
        text = (f'Die wöchentliche Prüfung vom {datum} hat Änderungen in den Quellen gefunden:\n\n' + '\n'.join(zeilen) +
                '\n\nIn jeder Datei steht pro Änderung die genaue Stelle in `data/js/`, zuerst Englisch (ALT und NEU), dann Deutsch '
                f'(jetziger Text und `{PH}` für deine Übersetzung). Die Links zeigen genau den Stand dieser Prüfung. '
                'Anleitung: README, Abschnitt „Wöchentliche Prüfung“.\n')
    else:
        text = f'Prüfung vom {datum}: keine Änderungen in den Quellen.\n'
    if hin:
        text += '\nHinweise:\n' + '\n'.join('- ' + h for h in hin) + '\n'
    print(text)
    github_ausgabe('Wöchentliche Ruling-Prüfung', text)
    if issue_datei and (any(anzahl.values()) or meta_neu['fehler'] or B.alt_behalten):
        titel = f'Ruling-Änderungen vom {datum}' if any(anzahl.values()) else f'Ruling-Prüfung vom {datum}: Quelle nicht erreichbar'
        open(issue_datei, 'w', encoding='utf-8').write(titel + '\n\n' + text)
    return 1 if (meta_neu['fehler'] or B.alt_behalten) else 0


def main():
    args = sys.argv[1:]

    def opt(name):
        if name in args:
            k = args.index(name)
            v = args[k + 1]
            del args[k:k + 2]
            return v
        return None
    here = os.path.dirname(os.path.abspath(__file__))
    root = opt('--root') or os.path.abspath(os.path.join(here, '..', '..'))
    stand = opt('--stand')
    ziel = opt('--ziel')
    issue = opt('--issue')
    pfade(root, stand)
    cmd = args[0] if args else 'woche'
    if cmd == 'abruf':
        d = os.path.abspath(args[1]) + os.sep
        m = abruf(d, args[2].split(',') if len(args) > 2 else None)
        print(json.dumps(m, ensure_ascii=False, indent=1))
    elif cmd == 'vergleich':
        S = Seite()
        B = vergleich(os.path.abspath(args[1]) + os.sep, os.path.abspath(args[2]) + os.sep, S)
        files = schreibe_txt(B, os.path.abspath(ziel or '.') + os.sep, heute().strftime('%d.%m.%Y')) if any(B.e.values()) else {}
        print(json.dumps({'anzahl': {k: len(v) for k, v in B.e.items()}, 'dateien': files, 'hinweise': B.hinweise,
                          'alt_behalten': sorted(B.alt_behalten)}, ensure_ascii=False, indent=1))
    elif cmd == 'woche':
        sys.exit(woche(issue))
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
