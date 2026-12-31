"""Tote Links finden: prüft alle Links in index.html, 404.html, README.md und data/js/*.js.

Läuft monatlich als GitHub Action "Links prüfen" (.github/workflows/links-pruefen.yml). Findet sie tote Links, legt sie
ein Issue "Tote Links gefunden" an (oder aktualisiert es); sind alle wieder in Ordnung, schließt sie es.

Tot heißt: Antwort 404 oder 410, oder die Adresse gibt es nicht mehr (Name unbekannt, Verbindung abgelehnt), auch beim
zweiten Versuch. Antworten wie 403 oder 429 (viele Seiten sperren Skripte, z. B. Pojo, Yugipedia, Fandom), Serverfehler
und Zeitüberschreitungen gelten als "unklar": Sie stehen im Bericht eingeklappt, lösen aber kein Issue aus.
Alte Foren, die es nicht mehr gibt und die als Beleg bewusst stehen bleiben, stehen in BEKANNT_TOT und werden nicht abgefragt.
Geprüft wird der Link so, wie die Seite ihn zeigt: alte Kompendium-Links von edisonformat.net, die index.html zu eigenen
Regelthemen macht, gelten als intern (siehe intern_ziele).

Aufruf (im Hauptordner):
    python3 -I tools/links_pruefen.py                    prüft und schreibt den Bericht auf den Bildschirm
    python3 -I tools/links_pruefen.py --bericht D.md     schreibt den Bericht (Markdown, für das Issue) nach D.md
    python3 -I tools/links_pruefen.py --nur HOST         nur Links zu diesem Host (zum Ausprobieren)
Exit 0: keine toten Links, 3: tote Links gefunden, 1: Fehler. Nur Python-Standardbibliothek.
Höflich: höchstens ein Abruf je Sekunde und Host, erst HEAD, bei Bedarf GET (nur der Anfang wird gelesen).
"""

import argparse
import concurrent.futures
import datetime
import glob
import html
import itertools
import os
import re
import socket
import ssl
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

ROOT = daten.ROOT
UA = 'Mozilla/5.0 (compatible; edison-rulings-linkpruefung/1.0; +https://github.com/speedyexotica/YGO-Edison-Ruling)'
URL = re.compile(r'https?://[^\s"\'<>\\)\]`]+')

# Bewusst belassen: Seiten gibt es nicht mehr, die Links bleiben als Beleg (Quellenverweise der Rulings)
BEKANNT_TOT = {
    'duelistgroundz.com': 'Forum abgeschaltet',
    # kein Archiv vorhanden (archive.org am 23.12.2026 geprüft)
    'www.cogonline.net/forum/threads/strike-ninja-special-summon.38226/': 'Thread gelöscht, kein Archiv',
}
# eigene Adressen: nicht abfragen (die Seite prüfen die Tests)
EIGEN = ('rulings.edisonformat.app', 'rulings.speedy-tools.info', 'github.com/speedyexotica/')


def fundorte():
    """{Link: set(Orte)}: Ort = Kartenname, "FAQ <i>", "Regel <id>" oder Dateiname."""
    orte = {}

    def merke(text, ort):
        for m in URL.finditer(text):
            u = html.unescape(m.group(0)).rstrip('.,;:!?“”‘’')
            if '.' in (urllib.parse.urlsplit(u).hostname or ''):  # nur echte Adressen, nicht "http://" im Text
                orte.setdefault(u, set()).add(ort)

    def walk(v, ort):
        if isinstance(v, str):
            merke(v, ort)
        elif isinstance(v, list):
            for x in v:
                walk(x, ort)
        elif isinstance(v, dict):
            for k, x in v.items():
                # cpu = Quellseite der „Separaten Regeln“: bleibt ein echter Link nach außen
                walk(x, ort + ' (Quelle)' if k == 'cpu' else ort)

    w, _ = daten.alle_pruefen()
    for name in ('EDCARDS', 'EDCARDS_DE'):
        for c in w[name]:
            walk(c.get('page'), c.get('name') or '?')
    for name in ('EDFAQ', 'EDFAQ_DE'):
        for it in w[name].get('items') or []:
            walk(it, f'FAQ {it.get("i")}')
    for name in ('EDRULES', 'EDRULES_DE'):
        r = w.get(name) or {}
        walk({k: v for k, v in r.items() if k != 'topics'}, 'Regeln (Übersicht)')
        for t in r.get('topics') or []:
            walk(t, f'Regel {t.get("id")}')
    for f in ['index.html', '404.html', 'README.md']:
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                merke(fh.read(), f)
    return orte


def intern_ziele():
    """Links, die index.html beim Anzeigen ersetzt (fixLinks, netTxt): {Link: Ersatz oder None für "intern"}.

    Alte Kompendium-Adressen von edisonformat.net und format-rules.html werden zu eigenen Regelthemen (#rules/<id>)
    oder, wenn das Thema jetzt bei einer Karte steht (RKARTE), zu dieser Karte,
    edisonrulings.org/home/ zu www.edisonformat.com/home/, db.ygorganization.com zu db.ygoresources.com.
    """
    with open(os.path.join(ROOT, 'index.html'), encoding='utf-8') as fh:
        html = fh.read()
    m = re.search(r'const CMAP = \{([^}]*)\}', html)
    cmap = dict(re.findall(r'"([\w-]+)":\s*"([\w-]+)"', m.group(1))) if m else {}
    # Frühere Regelthemen, die jetzt bei einer Karte stehen (index.html RKARTE): Link führt zur Karte
    m = re.search(r'const RKARTE = \{([^}]*)\}', html)
    karte = set(re.findall(r'([\w-]+):\s*"', m.group(1))) if m else set()
    w, _ = daten.alle_pruefen()
    ids = {t.get('id') for t in (w.get('EDRULES') or {}).get('topics') or []}

    def ersatz(u, orte):
        m = re.match(r'https?://(?:www\.)?edisonformat\.(?:com/format-rules\.html|net/rules/compendium/([A-Za-z0-9-]+))$', u)
        if m:
            tid = (m.group(1) or 'end-of-turn-discard').lower()
            tid = cmap.get(tid, tid)
            # extern bleiben: Quelle des Regelthemas selbst (index.html: id !== self) und Links fest in index.html
            if tid in ids and f'Regel {tid}' not in orte and 'index.html' not in orte:
                return None
            if tid in karte and 'index.html' not in orte and not any(o.endswith(' (Quelle)') for o in orte):
                return None
        if u.startswith('https://edisonrulings.org/home/'):
            return u.replace('https://edisonrulings.org/home/', 'https://www.edisonformat.com/home/')
        if u.startswith('https://db.ygorganization.com/'):
            return u.replace('https://db.ygorganization.com/', 'https://db.ygoresources.com/')
        return u

    return ersatz


def bekannt(u):
    rest = re.sub(r'^https?://', '', u)
    for k, grund in BEKANNT_TOT.items():
        if rest == k or rest.startswith(k.rstrip('/') + '/') or rest.split('/')[0] == k:
            return grund
    return None


_takt = {}
_sperre = threading.Lock()


def warte(host):
    """Höchstens ein Abruf je Sekunde und Host."""
    with _sperre:
        jetzt = time.monotonic()
        t = max(jetzt, _takt.get(host, 0))
        _takt[host] = t + 1.0
    if t > jetzt:
        time.sleep(t - jetzt)


def abruf(u, methode):
    req = urllib.request.Request(u, method=methode, headers={'User-Agent': UA, 'Accept': '*/*'})
    if methode == 'GET':
        req.add_header('Range', 'bytes=0-1023')
    try:
        with urllib.request.urlopen(req, timeout=25, context=ssl.create_default_context()) as r:
            if methode == 'GET':
                r.read(1024)
            return r.status, ''
    except urllib.error.HTTPError as e:
        return e.code, ''
    except urllib.error.URLError as e:
        g = e.reason
        if isinstance(g, socket.gaierror):
            return 0, 'Adresse unbekannt'
        if isinstance(g, ConnectionRefusedError):
            return 0, 'Verbindung abgelehnt'
        if isinstance(g, (socket.timeout, TimeoutError)):
            return -1, 'Zeitüberschreitung'
        return -1, str(g)[:80]
    except (socket.timeout, TimeoutError):
        return -1, 'Zeitüberschreitung'
    except Exception as e:  # noqa: BLE001 - jeder andere Fehler gilt als unklar
        return -1, type(e).__name__


def pruefe(u):
    """('ok'|'tot'|'unklar', Antwort)."""
    host = urllib.parse.urlsplit(u).hostname or ''
    ergebnis = None
    for versuch in range(2):
        warte(host)
        code, grund = abruf(u, 'HEAD')
        # manche Server mögen kein HEAD (403, 405, 501 oder Verbindung getrennt): dann einmal GET
        if code in (403, 405, 501) or (code == -1 and grund != 'Zeitüberschreitung'):
            warte(host)
            code, grund = abruf(u, 'GET')
        if 200 <= code < 400 or code == 416:
            return 'ok', str(code)
        if code in (404, 410):
            ergebnis = ('tot', str(code))
        elif code == 0:
            ergebnis = ('tot', grund)
        else:
            ergebnis = ('unklar', str(code) if code > 0 else grund)
        if ergebnis[0] == 'unklar' or versuch:
            break
        time.sleep(10)  # tot: nach kurzer Pause ein zweites Mal, gegen kurze Aussetzer
    return ergebnis


def bericht(tot, unklar, alt, n):
    heute = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime('%d.%m.%Y')
    z = [f'## Tote Links (Stand {heute})', '']
    if tot:
        z += [f'Die monatliche Prüfung hat **{len(tot)}** von {n} Links gefunden, die nicht mehr gehen '
              '(404, 410 oder Adresse unbekannt, auch beim zweiten Versuch).', '',
              '| Link | Antwort | Wo |', '|---|---|---|']
        for u, a, wo in tot:
            z.append(f'| {u} | {a} | {wo} |')
        z += ['', 'Ersatz: oft gibt es eine Archivkopie. `https://web.archive.org/web/2010*/` vor den Link setzen und im '
              'Browser öffnen. Ist der Link gewollt tot (Beleg für ein Ruling), ihn in `BEKANNT_TOT` in '
              '`tools/links_pruefen.py` eintragen.']
    else:
        z.append(f'Alle {n} geprüften Links gehen (oder antworten nur Skripten nicht, siehe unten).')
    if unklar:
        z += ['', f'<details><summary>Unklar ({len(unklar)} Links): Seite sperrt vermutlich Skripte, im Browser prüfen'
              '</summary>', '', '| Link | Antwort | Wo |', '|---|---|---|']
        for u, a, wo in unklar:
            z.append(f'| {u} | {a} | {wo} |')
        z += ['', '</details>']
    if alt:
        z += ['', f'Nicht geprüft, bekannt tot und bewusst belassen: {alt} Links (`BEKANNT_TOT` in tools/links_pruefen.py).']
    z += ['', '_Erstellt von der Action „Links prüfen“ (tools/links_pruefen.py)._']
    return '\n'.join(z) + '\n'


def main():
    ap = argparse.ArgumentParser(description='Tote Links finden.')
    ap.add_argument('--bericht', help='Bericht (Markdown) in diese Datei schreiben')
    ap.add_argument('--nur', help='nur Links zu diesem Host')
    a = ap.parse_args()
    try:
        orte = fundorte()
    except daten.DatenFehler as e:
        print(f'Fehler: {e}', file=sys.stderr)
        sys.exit(1)
    ersatz = intern_ziele()
    for u in list(orte):  # so prüfen, wie die Seite den Link zeigt
        e = ersatz(u, orte[u])
        if e != u:
            o = orte.pop(u)
            if e:
                orte.setdefault(e, set()).update(o)
    alt = 0
    liste = []
    for u in sorted(orte):
        if any(e in u for e in EIGEN):
            continue
        if bekannt(u):
            alt += 1
            continue
        if a.nur and (urllib.parse.urlsplit(u).hostname or '') != a.nur:
            continue
        liste.append(u)
    print(f'{len(liste)} Links werden geprüft ({alt} bekannt tot, nicht geprüft) …', file=sys.stderr)
    # Hosts abwechselnd abfragen: so arbeiten die 8 Abrufe an verschiedenen Seiten und warten nicht alle auf einen Host
    je_host = {}
    for u in liste:
        je_host.setdefault(urllib.parse.urlsplit(u).hostname or '', []).append(u)
    reihe = [u for runde in itertools.zip_longest(*je_host.values()) for u in runde if u]
    erg = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        auftraege = {ex.submit(pruefe, u): u for u in reihe}
        for n, f in enumerate(concurrent.futures.as_completed(auftraege), 1):
            erg[auftraege[f]] = f.result()
            if n % 100 == 0:
                print(f'… {n} von {len(reihe)} geprüft', file=sys.stderr, flush=True)

    def wo(u):
        o = sorted(orte[u])
        return ', '.join(o[:6]) + (f' (+{len(o) - 6})' if len(o) > 6 else '')

    tot = [(u, erg[u][1], wo(u)) for u in liste if erg[u][0] == 'tot']
    unklar = [(u, erg[u][1], wo(u)) for u in liste if erg[u][0] == 'unklar']
    text = bericht(tot, unklar, alt, len(liste))
    if a.bericht:
        with open(a.bericht, 'w', encoding='utf-8') as f:
            f.write(text)
    print(text)
    print(f'Ergebnis: {len(liste) - len(tot) - len(unklar)} in Ordnung, {len(tot)} tot, {len(unklar)} unklar.',
          file=sys.stderr)
    sys.exit(3 if tot else 0)


if __name__ == '__main__':
    main()
