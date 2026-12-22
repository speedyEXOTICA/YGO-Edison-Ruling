"""Erstes TCG-Set je Karte (Feld page.fs in data/js/cards-en.js) aus den Set-Daten von YGOPRODeck.

Aufruf (im Hauptordner):  python3 -I tools/erstes_set.py            holt die Daten von db.ygoprodeck.com (ca. 22 MB)
                          python3 -I tools/erstes_set.py --quelle DIR  nimmt DIR/cardinfo.json und DIR/cardsets.json

page.fs = [Kartennummer, Set-Name, Datum JJJJ-MM-TT]. Regel: frühester TCG-Druck laut YGOPRODeck (Set-Datum tcg_date).
Eine "Sneak Peek Participation Card" zählt nicht, wenn dieselbe Karte bis 31 Tage später in einem regulären Set erschien
(die Teilnehmerkarte ist dann nur die Vorschau auf dieses Set). Am selben Tag gehen reguläre Produkte vor Promo-Karten,
danach entscheidet die Kartennummer. Karten ohne Treffer (Sammel-Einträge wie "Spirit Monsters") bekommen kein fs.
Danach: Seite prüfen und hochladen; die GitHub Action "Seite aktualisieren" sorgt dafür, dass Besucher die neue Fassung bekommen.
"""

import argparse
import datetime
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

API = 'https://db.ygoprodeck.com/api/v7/'
UA = 'edison-rulings-werkzeug/1.0'
PROMO = re.compile(r"\b(promo|promotional|participation|sneak peek|prize|subscription|tins?|jump|mcdonald's|championship)\b", re.I)


def holen(name, quelle):
    if quelle:
        with open(os.path.join(quelle, name + '.json'), encoding='utf-8') as f:
            return json.load(f)
    req = urllib.request.Request(API + name + '.php', headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def ist_promo(set_name):
    return bool(PROMO.search(set_name))


def tag(s):
    return datetime.date.fromisoformat(s)


def erstes_set(karte, datum):
    drucke = sorted((datum[s['set_name']], ist_promo(s['set_name']), s['set_code'], s['set_name'])
                    for s in karte.get('card_sets') or [] if s.get('set_name') in datum)
    if not drucke:
        return None
    wahl = drucke[0]
    if 'sneak peek' in wahl[3].lower():
        regulaer = [d for d in drucke if 'sneak peek' not in d[3].lower()]
        if regulaer and (tag(regulaer[0][0]) - tag(wahl[0])).days <= 31:
            wahl = regulaer[0]
    return [wahl[2], wahl[3], wahl[0]]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--quelle', help='Ordner mit cardinfo.json und cardsets.json statt Download')
    a = ap.parse_args()
    info = holen('cardinfo', a.quelle)['data']
    sets = holen('cardsets', a.quelle)
    datum = {}
    for s in sets:
        if s.get('tcg_date'):
            datum.setdefault(s['set_name'], s['tcg_date'])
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
        fs = erstes_set(k, datum) if k else None
        if not fs:
            ohne.append(p['en'])
            p.pop('fs', None)
            continue
        if p.get('fs') != fs:
            neu += 1
        # fs gleich hinter dem Datum "d" einordnen (besser lesbar)
        alt = dict(p)
        alt.pop('fs', None)
        p.clear()
        for key, val in alt.items():
            p[key] = val
            if key == 'd':
                p['fs'] = fs
        if 'fs' not in p:
            p['fs'] = fs
    daten.schreiben('cards-en.js', {'EDCARDS': karten})
    print(f'Erstes TCG-Set: {neu} Karten neu oder geändert, {len(ohne)} ohne Treffer: {", ".join(ohne) or "-"}')


if __name__ == '__main__':
    main()
