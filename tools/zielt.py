"""Angabe "zielt / zielt nicht" je Karte (Felder page.tg und page.tgn in data/js/cards-en.js, page.tgnDe in cards-de.js)
aus der Kartenliste von edisonrulings.org (data/cards.json, Felder "targets" und "targetsNote").

Aufruf (im Hauptordner):  python3 -I tools/zielt.py               holt https://edisonrulings.org/data/cards.json (ca. 6 MB)
                          python3 -I tools/zielt.py --quelle DATEI  nimmt eine gespeicherte cards.json

page.tg = 1 (mindestens ein Effekt zielt) oder 0 (zielt nicht). page.tgn = Hinweis, welcher Effekt zielt (Englisch, nur bei
tg 1 und nur, wenn die Quelle einen nennt), page.tgnDe = derselbe Hinweis auf Deutsch (Liste DE unten). Ein Hinweis bei
tg 0 wird wie auf edisonrulings.org nicht gezeigt. Zuordnung: erst Passcode, dann Name; Karten ohne Treffer (Sammel-Einträge
wie "Spirit Monsters") bekommen nichts. Neue Hinweise ohne deutsche Fassung meldet das Skript; dann unten in DE ergänzen.
Danach: Seite prüfen und hochladen; die GitHub Action "Seite aktualisieren" sorgt dafür, dass Besucher die neue Fassung bekommen.
"""

import argparse
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

URL = 'https://edisonrulings.org/data/cards.json'
UA = 'edison-rulings-werkzeug/1.0'

# Hinweis der Quelle (Englisch) -> deutsche Fassung
DE = {
    'the monster it equips to (on activation)': 'das Monster, mit dem sie ausgerüstet wird (bei der Aktivierung)',
    'the first part of the effect': 'der erste Teil des Effekts',
    'the first effect': 'der erste Effekt',
    'the last effect': 'der letzte Effekt',
    'the second effect': 'der zweite Effekt',
    'when it becomes an Equip Card': 'wenn sie zur Ausrüstungskarte wird',
    'both parts of the effect': 'beide Teile des Effekts',
    'both effects': 'beide Effekte',
    'the second part of the effect': 'der zweite Teil des Effekts',
    'continuously only after the monster is Summoned': 'dauerhaft erst, nachdem das Monster beschworen wurde',
    'both when it becomes an Equip Card and the second effect':
        'sowohl, wenn sie zur Ausrüstungskarte wird, als auch der zweite Effekt',
    'the first part of the last effect': 'der erste Teil des letzten Effekts',
    'both when it becomes an Equip Card and the last effect':
        'sowohl, wenn sie zur Ausrüstungskarte wird, als auch der letzte Effekt',
    'the second-to-last effect': 'der vorletzte Effekt',
    'the second to last effect': 'der vorletzte Effekt',
    'all parts of the last effect': 'alle Teile des letzten Effekts',
    'the fifth effect': 'der fünfte Effekt',
    'the Heads effect': 'der Effekt bei „Kopf“',
    'the Tails effect': 'der Effekt bei „Zahl“',
    'the first effect and the first part of the second effect':
        'der erste Effekt und der erste Teil des zweiten Effekts',
    'the second part of the second effect': 'der zweite Teil des zweiten Effekts',
    'the first part of the second effect': 'der erste Teil des zweiten Effekts',
    'both parts of the first effect': 'beide Teile des ersten Effekts',
    'the third effect': 'der dritte Effekt',
    'the EARTH effect': 'der ERDE-Effekt',
    'both the first part of the first effect and the last effect':
        'sowohl der erste Teil des ersten Effekts als auch der letzte Effekt',
    'the second and third effects': 'der zweite und der dritte Effekt',
    'the first part of the first effect and the last effect': 'der erste Teil des ersten Effekts und der letzte Effekt',
    'the first two parts of the effect': 'die ersten beiden Teile des Effekts',
    'the first effect and the second effect': 'der erste und der zweite Effekt',
    'the second effect and the last effect': 'der zweite und der letzte Effekt',
    'continuously only after it becomes an Equip Card': 'dauerhaft erst, nachdem sie zur Ausrüstungskarte geworden ist',
    'continuously only after the monsters are Summoned': 'dauerhaft erst, nachdem die Monster beschworen wurden',
    'the first part of the third effect and the second part of the last effect':
        'der erste Teil des dritten Effekts und der zweite Teil des letzten Effekts',
    'the second effect and the second part of the last effect':
        'der zweite Effekt und der zweite Teil des letzten Effekts',
    'the first part of the Attack Position effect': 'der erste Teil des Effekts in Angriffsposition',
    'the Attack Position effect': 'der Effekt in Angriffsposition',
    '1 Spell/Trap your opponent controls, incl. a monster treated as an Equip Spell':
        '1 Zauber/Falle, die dein Gegner kontrolliert, auch ein Monster, das als Ausrüstungszauber behandelt wird',
    'all three effects': 'alle drei Effekte',
    'both the second-to-last and the last effect': 'sowohl der vorletzte als auch der letzte Effekt',
    'the second-to-last and last effects': 'der vorletzte und der letzte Effekt',
    'the first part of the first effect': 'der erste Teil des ersten Effekts',
}
FELDER = ('tg', 'tgn')


def holen(quelle):
    if quelle:
        with open(quelle, encoding='utf-8') as f:
            return json.load(f)
    req = urllib.request.Request(URL, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--quelle', help='gespeicherte cards.json von edisonrulings.org statt Download')
    a = ap.parse_args()
    liste = holen(a.quelle)
    per_id, per_name = {}, {}
    for k in liste:
        if k.get('id'):
            per_id[str(k['id']).zfill(8)] = k
        per_name.setdefault(k['name'].lower(), k)

    _, w = daten.lesen('cards-en.js')
    _, wd = daten.lesen('cards-de.js')
    karten, karten_de = w['EDCARDS'], wd['EDCARDS_DE']
    neu, ohne, fehlt_de, ja = 0, [], set(), 0
    for e, d in zip(karten, karten_de):
        p, pd = e['page'], d.get('page')
        if p.get('g'):
            continue
        k = per_id.get(str(e.get('passcode') or '').zfill(8)) if e.get('passcode') else None
        k = k or per_name.get(p['en'].lower()) or per_name.get((p.get('nn') or '').lower())
        wv = {}
        if k is None or not isinstance(k.get('targets'), bool):
            ohne.append(p['en'])
        else:
            wv['tg'] = 1 if k['targets'] else 0
            ja += wv['tg']
            note = (k.get('targetsNote') or '').strip()
            if wv['tg'] and note:
                wv['tgn'] = note
                if note not in DE:
                    fehlt_de.add(note)
        if any(p.get(f) != wv.get(f) for f in FELDER):
            neu += 1
        # hinter die Kartenwerte (df/ra/t) einordnen, vor das Datum "d"
        alt = {key: val for key, val in p.items() if key not in FELDER}
        p.clear()
        for key, val in alt.items():
            if key == 'd':
                p.update(wv)
            p[key] = val
        if 'd' not in alt:
            p.update(wv)
        if pd is not None:
            # deutscher Hinweis gleich hinter den Namen "de" (dann ändert sich in der Datei nur diese eine Zeile)
            alt_de = {key: val for key, val in pd.items() if key != 'tgnDe'}
            pd.clear()
            for key, val in alt_de.items():
                pd[key] = val
                if key == 'de' and wv.get('tgn') in DE:
                    pd['tgnDe'] = DE[wv['tgn']]
            if 'de' not in alt_de and wv.get('tgn') in DE:
                pd['tgnDe'] = DE[wv['tgn']]
    daten.schreiben('cards-en.js', {'EDCARDS': karten})
    daten.schreiben('cards-de.js', {'EDCARDS_DE': karten_de})
    print(f'Zielt: {neu} Karten neu oder geändert, {ja} zielen, {len(ohne)} ohne Treffer: {", ".join(ohne) or "-"}')
    if fehlt_de:
        print('Hinweise ohne deutsche Fassung (in tools/zielt.py, Liste DE, ergänzen):\n  ' + '\n  '.join(sorted(fehlt_de)))


if __name__ == '__main__':
    main()
