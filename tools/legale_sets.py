"""Abschnitt "Legale Sets" im Regelthema "Kartenkürzel & Sets" (id card-abbreviations) in data/js/faq-en.js und
faq-de.js aus edisonformat.com.

Aufruf (im Hauptordner):  python3 -I tools/legale_sets.py               holt https://www.edisonformat.com/legal-sets.html
                          python3 -I tools/legale_sets.py --datei X.html  nimmt eine gespeicherte Seite

Liest die Tabellen der Seite (Produkt, Erscheinungsdatum in Nordamerika, Set-Code) und die Liste der JUMP-, Manga- und
Preiskarten und schreibt daraus den Abschnitt auf Englisch (EDRULES) und Deutsch (EDRULES_DE). Produktnamen und Codes
bleiben englisch, Datumsangaben werden auf Deutsch umgestellt. Den Abschnitt "Kartenkürzel" übernimmt das Skript
unverändert; Zusammensetzen und Schreiben des Themas macht tools/abkuerzungen.py (thema_schreiben). Bis 24.12.2026 war
"Legale Sets" ein eigenes Thema (id legal-sets).
"""

import argparse
import html
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import abkuerzungen  # noqa: E402
import daten  # noqa: E402

URL = 'https://www.edisonformat.com/legal-sets.html'
UA = 'edison-rulings-pruefung/1.0'  # mit einer Browser-Kennung antwortet die Seite mit einer Prüfseite
KATEGORIEN = [
    ('Core Sets', 'Core Sets (Haupt-Sets)'),
    ('Side Sets', 'Side Sets (Neben-Sets)'),
    ('Tournament and Promotional Packs', 'Turnier- und Promo-Packs'),
    ('Decks', 'Decks (Starter und Structure Decks)'),
    ('Video Game Promotional Cards', 'Promo-Karten aus Videospielen'),
]
JUMP = 'JUMP, Manga, and Prize Cards'
MONATE = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
          'December']
MONATE_DE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November',
             'Dezember']
MONAT_RE = r'\b(?:' + '|'.join(MONATE) + r')\b'
JUMP_DE = {
    'Latest SJC Prize Card': 'Neueste SJC-Preiskarte',
    'Latest JUMP Subscription Promo': 'Neueste JUMP-Abo-Promokarte',
    'Latest Yu-Gi-Oh! GX Manga Promo': 'Neueste Promokarte aus dem Yu-Gi-Oh!-GX-Manga',
}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.zeilen, self.aus = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.aus += 1

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.aus -= 1

    def handle_data(self, d):
        d = d.replace('\u200b', '').strip()
        if d and not self.aus:
            self.zeilen.append(re.sub(r'\s+', ' ', d))


def lesen(text):
    p = Text()
    p.feed(text)
    L = p.zeilen
    try:
        a, b = L.index(KATEGORIEN[0][0]), L.index(JUMP)
    except ValueError:
        raise SystemExit('Seite hat sich verändert: Überschrift "Core Sets" oder "' + JUMP + '" nicht gefunden.')
    sets, kat, puffer = [], None, []
    namen = [k for k, _ in KATEGORIEN]
    for z in L[a:b]:
        if z in namen:
            kat, puffer = z, []
            continue
        if z in ('PRODUCT NAME', 'NORTH AMERICAN RELEASE DATE', 'SET CODE') or z.lower().startswith('*only'):
            continue
        puffer.append(z)
        m = re.search(r'\[\s*([^\]]+?)\s*\]\*?$', ' '.join(puffer))
        if not m or ']' not in z:
            continue
        vorne = ' '.join(puffer)[:m.start()].strip()
        d = re.search('(' + MONAT_RE + r'.*|\d{4}\*?)$', vorne)
        name = (vorne[:d.start()] if d else vorne).strip()
        datum = d.group(1).strip() if d else ''
        eu = '*' in name or '*' in datum or ' '.join(puffer).rstrip().endswith('*')
        sets.append({'kat': kat, 'name': name.rstrip('* '), 'datum': datum.rstrip('* '),
                     'code': re.sub(r'\s+', '', m.group(1)), 'eu': eu})
        puffer = []
    jump, rest = [], L[b + 1:]
    for i, z in enumerate(rest):
        if z.startswith('Latest ') and i + 2 < len(rest):
            jump.append((z, rest[i + 1].strip('"“”'), rest[i + 2]))
    if len(sets) < 100:
        raise SystemExit(f'Nur {len(sets)} Sets erkannt, die Seite hat sich wohl verändert.')
    return sets, jump


def datum_de(s):
    s = re.sub(MONAT_RE + r' (\d{1,2}), (\d{4})',
               lambda m: f'{int(m.group(1)):02d}.{MONATE.index(m.group(0).split()[0]) + 1:02d}.{m.group(2)}', s)
    s = re.sub(MONAT_RE, lambda m: MONATE_DE[MONATE.index(m.group(0))], s)
    return s.replace(' - ', ' bis ').replace(', &', ' und').replace(' & ', ' und ')


def esc(s, attr=False):
    return html.escape(s, quote=attr)


def karte(name, per_name, de):
    e = per_name.get(name.lower())
    if not e:
        return esc(name)
    n = e['page']['en']
    return f'<a href="#" class="rc" data-n="{esc(n, True)}">{esc(de.get(n, n) if de is not None else n)}</a>'


def bauen(sets, jump, per_name, de_namen):
    def tabelle(kat, kopf, dat):
        z = ''.join(f'<tr><td>{esc(s["code"])}</td><td>{esc(s["name"])}{"*" if s["eu"] else ""}</td>'
                    f'<td>{esc(dat(s["datum"]))}</td></tr>' for s in sets if s['kat'] == kat)
        return f'<div class="tw"><table><thead><tr>{"".join("<th>" + k + "</th>" for k in kopf)}</tr></thead><tbody>{z}</tbody></table></div>'

    en = ['<p>These sets are legal in Edison Format. The date is the North American release date, the code is the '
          'set code printed on the cards. Cards that were only printed in later sets are not legal.</p>']
    de = ['<p>Diese Sets sind im Edison-Format erlaubt. Das Datum ist der Erscheinungstag in Nordamerika, der Code steht '
          'so auf den Karten. Karten, die erst in späteren Sets gedruckt wurden, sind nicht erlaubt.</p>']
    for k, kde in KATEGORIEN:
        # h4: die Gruppen stehen unter der Abschnittsüberschrift "Legale Sets" (h3)
        en.append(f'<h4>{esc(k)}</h4>' + tabelle(k, ['Code', 'Product', 'Release (North America)'], lambda x: x))
        de.append(f'<h4>{esc(kde)}</h4>' + tabelle(k, ['Code', 'Produkt', 'Erschienen (Nordamerika)'], datum_de))
    if any(s['eu'] for s in sets):
        en.append('<p>* Only released in Europe, but legal.</p>')
        de.append('<p>* Nur in Europa erschienen, aber erlaubt.</p>')
    if jump:
        en.append('<h4>JUMP, Manga and Prize Cards</h4><p>Legal up to and including these cards:</p><ul>' + ''.join(
            f'<li>{esc(a)}: “{karte(n, per_name, None)}” ({esc(c)})</li>' for a, n, c in jump) + '</ul>')
        de.append('<h4>JUMP-, Manga- und Preiskarten</h4><p>Erlaubt bis einschließlich dieser Karten:</p><ul>' + ''.join(
            f'<li>{esc(JUMP_DE.get(a, a))}: „{karte(n, per_name, de_namen)}“ ({esc(c)})</li>' for a, n, c in jump) + '</ul>')
    return ''.join(en), ''.join(de)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--datei', help='gespeicherte legal-sets.html statt Download')
    a = ap.parse_args()
    if a.datei:
        with open(a.datei, encoding='utf-8', errors='replace') as f:
            text = f.read()
    else:
        req = urllib.request.Request(URL, headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            text = r.read().decode('utf-8', 'replace')
    sets, jump = lesen(text)
    karten_en = daten.lesen('cards-en.js')[1]['EDCARDS']
    karten_de = daten.lesen('cards-de.js')[1]['EDCARDS_DE']
    per_name = {e['page']['en'].lower(): e for e in karten_en}
    de_namen = {e['page']['en']: (d.get('page') or {}).get('de') or e['page']['en'] for e, d in zip(karten_en, karten_de)}
    abkuerzungen.thema_schreiben(sets=bauen(sets, jump, per_name, de_namen))
    n = {k: sum(1 for s in sets if s['kat'] == k) for k, _ in KATEGORIEN}
    print('Legale Sets:', ', '.join(f'{k} {v}' for k, v in n.items()), f'| JUMP/Manga/Preis {len(jump)}',
          f'| Regelthema „{abkuerzungen.TITEL[1]}“ ({abkuerzungen.THEMA}) geschrieben.')


if __name__ == '__main__':
    main()
