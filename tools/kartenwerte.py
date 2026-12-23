"""Attribut, Typ, Stufe, ATK und DEF je Karte (Felder page.at, page.ra, page.lv, page.ak, page.df in data/js/cards-en.js)
aus den Kartendaten von YGOPRODeck.

Aufruf (im Hauptordner):  python3 -I tools/kartenwerte.py              holt die Daten von db.ygoprodeck.com (ca. 22 MB)
                          python3 -I tools/kartenwerte.py --quelle DIR   nimmt DIR/cardinfo.json statt Download

Monster: at = Attribut (z. B. "LIGHT"), ra = Typ (z. B. "Dragon"), lv = Stufe, ak/df = ATK/DEF (-1 = "?").
Zauber und Fallen: nur ra = Art ("Quick-Play", "Continuous", "Counter", "Equip", "Field", "Normal", "Ritual").
Die Seite übersetzt diese Werte selbst ins Deutsche (Liste in index.html, ATTR_DE/RACE_DE). Karten ohne Treffer
(Sammel-Einträge wie "Spirit Monsters") bekommen keine Werte. Zuordnung wie tools/erstes_set.py: erst Passcode, dann Name.
Danach: Seite prüfen und hochladen; die GitHub Action "Seite aktualisieren" sorgt dafür, dass Besucher die neue Fassung bekommen.
"""

import argparse
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

API = 'https://db.ygoprodeck.com/api/v7/cardinfo.php'
UA = 'edison-rulings-werkzeug/1.0'
FELDER = ('at', 'ra', 'lv', 'ak', 'df')


def holen(quelle):
    if quelle:
        with open(os.path.join(quelle, 'cardinfo.json'), encoding='utf-8') as f:
            return json.load(f)['data']
    req = urllib.request.Request(API, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)['data']


def werte(k):
    """Die Felder für eine YGOPRODeck-Karte k (nur vorhandene)."""
    if k.get('type') in ('Spell Card', 'Trap Card'):
        return {'ra': k['race']} if k.get('race') else {}
    w = {}
    if k.get('attribute'):
        w['at'] = k['attribute']
    if k.get('race'):
        w['ra'] = k['race']
    if isinstance(k.get('level'), int):
        w['lv'] = k['level']
    for feld, quelle in (('ak', 'atk'), ('df', 'def')):
        if isinstance(k.get(quelle), int):
            w[feld] = k[quelle]
    return w


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--quelle', help='Ordner mit cardinfo.json statt Download')
    a = ap.parse_args()
    info = holen(a.quelle)
    per_id, per_name = {}, {}
    for k in info:
        for b in k.get('card_images') or []:
            per_id[str(b['id']).zfill(8)] = k
        per_id[str(k['id']).zfill(8)] = k
        per_name.setdefault(k['name'].lower(), k)

    _, w = daten.lesen('cards-en.js')
    karten = w['EDCARDS']
    neu, ohne = 0, []
    for e in karten:
        p = e['page']
        if p.get('g'):
            continue
        k = per_id.get(str(e.get('passcode') or '').zfill(8)) if e.get('passcode') else None
        k = k or per_name.get(p['en'].lower()) or per_name.get((p.get('nn') or '').lower())
        wv = werte(k) if k else {}
        if not wv:
            ohne.append(p['en'])
        if any(p.get(f) != wv.get(f) for f in FELDER):
            neu += 1
        # die Werte gleich hinter dem Kartentyp "t" einordnen (besser lesbar)
        alt = {key: val for key, val in p.items() if key not in FELDER}
        p.clear()
        for key, val in alt.items():
            p[key] = val
            if key == 't':
                p.update(wv)
        if 't' not in alt:
            p.update(wv)
    daten.schreiben('cards-en.js', {'EDCARDS': karten})
    print(f'Kartenwerte: {neu} Karten neu oder geändert, {len(ohne)} ohne Treffer: {", ".join(ohne) or "-"}')


if __name__ == '__main__':
    main()
