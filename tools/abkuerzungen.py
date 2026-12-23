"""Abkürzungen der Community je Karte (Feld page.ab in data/js/cards-en.js), damit die Suche z. B. "MST" oder "LADD" findet.

Aufruf (im Hauptordner):  python3 -I tools/abkuerzungen.py

Die Liste unten ist von Hand gepflegt. Grundlage: Kürzel, die in den FAQs von edisonrulings.org vorkommen (dort jeweils
zusammen mit der Karte genannt), dazu verbreitete Kürzel der Edison-Community. Ein Kürzel darf zu mehreren Karten gehören.
Kürzel, die schon am Anfang des Kartennamens stehen (DNA, DDR), braucht es nicht. Zum Ändern: Liste anpassen, Skript
laufen lassen, Seite prüfen und hochladen. Das Skript bricht ab, wenn ein Kartenname nicht (mehr) passt.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

# Kürzel -> Kartennamen (Englisch, wie page.en)
LISTE = {
    'AFD': ['Ancient Fairy Dragon'],
    'AoD': ['Allure of Darkness'],
    'BfaDD': ['Burial from a Different Dimension'],
    'BLS': ['Black Luster Soldier - Envoy of the Beginning'],
    'BoM': ['Book of Moon'],
    'BRD': ['Black Rose Dragon'],
    'BtH': ['Bottomless Trap Hole'],
    'CCV': ['Crush Card Virus'],
    'CED': ['Chaos Emperor Dragon - Envoy of the End'],  # nicht Compulsory Evacuation Device (Nutzer, 23.12.2026)
    'CD': ['Cyber Dragon'],  # Nutzer, 23.12.2026 (kein CyDra)
    'CoLB': ['Charge of the Light Brigade'],
    'CotH': ['Call of the Haunted'],
    'DAD': ['Dark Armed Dragon'],
    'DDV': ['Deck Devastation Virus'],
    'DDWL': ['D.D. Warrior Lady'],
    'DMoC': ['Dark Magician of Chaos'],
    'E-Con': ['Enemy Controller'],
    'EEV': ['Eradicator Epidemic Virus'],
    'HFD': ["Harpie's Feather Duster"],
    'IMT': ['Interdimensional Matter Transporter'],
    'IMDT': ['Interdimensional Matter Transporter'],
    'JD': ['Judgment Dragon'],
    'LADD': ['Light and Darkness Dragon'],
    'MBAAS': ['My Body as a Shield'],
    'MF': ['Mirror Force'],
    'MoF': ['Magician of Faith'],
    'MST': ['Mystical Space Typhoon'],
    'Plague': ['Plaguespreader Zombie'],  # statt PSZ (Nutzer, 23.12.2026)
    'PMD': ['Prime Material Dragon'],
    'PoA': ['Pot of Avarice'],
    'PWWB': ['Phoenix Wing Wind Blast'],
    'RDA': ['Red Dragon Archfiend'],
    'REDMD': ['Red-Eyes Darkness Metal Dragon'],
    'RFTDD': ['Return from the Different Dimension'],
    'RoD': ['Ring of Destruction'],
    'ROTA': ['Reinforcement of the Army'],
    'SoRL': ['Swords of Revealing Light'],
    'TBF': ['Treeborn Frog'],
    'TER': ['Thousand-Eyes Restrict'],
    'TIV': ['Tribe-Infecting Virus'],
    'TKRO': ['Thunder King Rai-Oh'],
    'TT': ['Torrential Tribute'],
}


def main():
    _, w = daten.lesen('cards-en.js')
    karten = w['EDCARDS']
    per_name = {e['page']['en']: e['page'] for e in karten}
    soll = {}
    for kuerzel, namen in LISTE.items():
        for n in namen:
            if n not in per_name:
                sys.exit(f'FEHLER: Karte "{n}" (Kürzel {kuerzel}) gibt es in cards-en.js nicht.')
            soll.setdefault(n, []).append(kuerzel)
    neu = 0
    for e in karten:
        p = e['page']
        ab = soll.get(p['en'])
        if p.get('ab') != ab:
            neu += 1
        # ab gleich hinter den Namen "en" einordnen (besser lesbar)
        alt = {key: val for key, val in p.items() if key != 'ab'}
        p.clear()
        for key, val in alt.items():
            p[key] = val
            if key == 'en' and ab:
                p['ab'] = ab
    daten.schreiben('cards-en.js', {'EDCARDS': karten})
    print(f'Abkürzungen: {len(LISTE)} Kürzel für {len(soll)} Karten, {neu} Karten neu oder geändert.')


if __name__ == '__main__':
    main()
