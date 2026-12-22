"""Gedruckter Kartentext vor der Errata (Feld page.pe in data/js/cards-en.js) aus YGO_ProxyForge.

Aufruf (im Hauptordner):  python3 -I tools/text_vor_errata.py               holt edison_errata.json von GitHub
                          python3 -I tools/text_vor_errata.py --datei X.json  nimmt eine heruntergeladene Datei

Quelle: https://github.com/GregorioCavulla/YGO_ProxyForge (Datei edison_errata.json, MIT-Lizenz), dort "Testi pre-errata
Edison": der Text, der in der Edison-Zeit auf der Karte gedruckt war, bevor Konami ihn per Errata geändert hat.
Übernommen wird nur der englische Text, und nur bei Karten, deren Text sich vom Kartentext auf edisonformat.com (Feld ct)
inhaltlich unterscheidet. Reine Formatunterschiede (Nummern wie (1)/(A), Satzzeichen, Material-Zeile) zählen nicht.
"""

import argparse
import difflib
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

URL = 'https://raw.githubusercontent.com/GregorioCavulla/YGO_ProxyForge/main/edison_errata.json'
SCHWELLE = 0.97  # ab dieser Ähnlichkeit gilt der Text als gleich


def vergleichbar(s):
    s = re.sub(r'^.*\b(?:Tuner|monsters?)\b.*\+.*$', '', s or '', flags=re.M)  # Material-Zeile von Synchro/Fusion
    s = re.sub(r'\((?:\d{1,2}|[A-Z])\)|[①-⑳Ⓐ-Ⓩ●]', ' ', s)
    return re.sub(r'\W+', ' ', s).lower().strip()


def aufraeumen(s):
    s = s.replace('\r', '').replace('â\x97\x8f', '●')  # kaputt kodiertes "●" in der Quelle
    s = s.replace('\u2018', "'").replace('\u2019', "'")
    return re.sub(r'[ \t]+\n', '\n', s).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--datei', help='edison_errata.json statt Download')
    a = ap.parse_args()
    if a.datei:
        with open(a.datei, encoding='utf-8') as f:
            quelle = json.load(f)
    else:
        req = urllib.request.Request(URL, headers={'User-Agent': 'edison-rulings-werkzeug/1.0'})
        with urllib.request.urlopen(req, timeout=60) as r:
            quelle = json.load(r)

    _, w = daten.lesen('cards-en.js')
    karten = w['EDCARDS']
    per_pc = {str(e.get('passcode') or '').lstrip('0'): e for e in karten if e.get('passcode')}
    per_name = {e['page']['en'].lower(): e for e in karten}
    gesetzt, gleich, fehlt = [], 0, []
    for e in karten:
        e['page'].pop('pe', None)
    for pc, v in sorted(quelle.items(), key=lambda x: x[1].get('name', '')):
        text = aufraeumen(((v.get('desc') or {}).get('en')) or '')
        e = per_pc.get(pc.lstrip('0')) or per_name.get((v.get('name') or '').lower())
        if not e or not text:
            fehlt.append(v.get('name') or pc)
            continue
        p = e['page']
        if difflib.SequenceMatcher(None, vergleichbar(p.get('ct')), vergleichbar(text)).ratio() >= SCHWELLE:
            gleich += 1
            continue
        alt = dict(p)
        p.clear()
        for key, val in alt.items():
            p[key] = val
            if key == 'ct':
                p['pe'] = text
        if 'pe' not in p:
            p['pe'] = text
        gesetzt.append(p['en'])
    daten.schreiben('cards-en.js', {'EDCARDS': karten})
    print(f'Text vor der Errata: {len(gesetzt)} Karten gesetzt, {gleich} gleich wie ct, nicht gefunden: {", ".join(fehlt) or "-"}')


if __name__ == '__main__':
    main()
