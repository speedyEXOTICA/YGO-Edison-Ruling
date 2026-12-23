"""Abkürzungen der Community je Karte (Feld page.ab in data/js/cards-en.js), damit die Suche z. B. "MST" oder "LADD" findet.
Dazu das Regelthema "Kartenkürzel" / "Card Abbreviations" (id card-abbreviations) in data/js/faq-en.js und faq-de.js:
eine Tabelle aller Kürzel mit englischem und deutschem Kartennamen (Kartenlinks), von A bis Z.

Aufruf (im Hauptordner):  python3 -I tools/abkuerzungen.py

Die Liste unten ist von Hand gepflegt. Grundlage: Kürzel, die in den FAQs von edisonrulings.org vorkommen (dort jeweils
zusammen mit der Karte genannt), dazu verbreitete Kürzel der Edison-Community. Ein Kürzel darf zu mehreren Karten gehören.
Kürzel, die schon am Anfang des Kartennamens stehen (DNA, DDR), braucht es nicht. Zum Ändern: Liste anpassen, Skript
laufen lassen, Seite prüfen und hochladen. Das Skript bricht ab, wenn ein Kartenname nicht (mehr) passt.
"""

import html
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
    thema_schreiben(karten)
    print(f'Abkürzungen: {len(LISTE)} Kürzel für {len(soll)} Karten, {neu} Karten neu oder geändert. '
          f'Regelthema „Kartenkürzel“ ({THEMA}) geschrieben.')


THEMA = 'card-abbreviations'
# Hinweise unter der Tabelle (Kürzel -> (Deutsch, Englisch)); nur, wo ein Kürzel mehr erklärt werden muss
HINWEISE = {
    'CED': ('„CED“ meint hier immer Chaos Emperor Dragon - Envoy of the End (Chaos-Imperatordrache - Gesandter des '
            'Endes), nicht Compulsory Evacuation Device (Zwangsevakuierungsgerät).',
            '“CED” always means Chaos Emperor Dragon - Envoy of the End here, not Compulsory Evacuation Device.'),
    'Plague': ('„Plague“ ist kein Kürzel aus Anfangsbuchstaben, sondern der übliche Spitzname von Plaguespreader Zombie '
               '(Seuchenverbreitender Zombie).',
               '“Plague” is not made of initials but the usual nickname of Plaguespreader Zombie.'),
    'IMT': ('Für Interdimensional Matter Transporter (Interdimensionaler Materietransporter) sind „IMT“ und „IMDT“ '
            'gebräuchlich.',
            'Both “IMT” and “IMDT” are used for Interdimensional Matter Transporter.'),
}


def esc(s, attr=False):
    return html.escape(s, quote=attr)


def link(en, text):
    return f'<a href="#" class="rc" data-n="{esc(en, True)}">{esc(text)}</a>'


def thema_bauen(karten_en, karten_de):
    """HTML des Regelthemas auf Englisch und Deutsch: Tabelle Kürzel | englischer Name | deutscher Name (A bis Z)."""
    de_name = {e['page']['en']: ((d.get('page') or {}).get('de') or e['page']['en']) for e, d in zip(karten_en, karten_de)}
    zeilen = sorted(((k, n) for k, namen in LISTE.items() for n in namen), key=lambda x: (x[0].lower(), x[1]))

    # Klasse kk: am Handy stehen die Namen untereinander (style.css); die role-Angaben halten die Tabelle für
    # Bildschirmleser zusammen, auch wenn das CSS dort die Darstellung der Zeilen ändert
    def tabelle(kopf):
        z = ''.join(f'<tr role="row"><td role="cell"><b>{esc(k)}</b></td><td role="cell">{link(n, n)}</td>'
                    f'<td role="cell">{link(n, de_name.get(n, n))}</td></tr>'
                    for k, n in zeilen)
        return ('<div class="tw"><table class="kk" role="table"><thead role="rowgroup"><tr role="row">'
                + ''.join(f'<th role="columnheader">{esc(x)}</th>' for x in kopf)
                + f'</tr></thead><tbody role="rowgroup">{z}</tbody></table></div>')

    hw = [HINWEISE[k] for k in sorted(HINWEISE, key=str.lower) if k in LISTE]
    en = ('<p>Players often shorten card names, usually to the initials of the <b>English</b> card name (MST = '
          '<b>M</b>ystical <b>S</b>pace <b>T</b>yphoon). German players use the same English abbreviations. This list '
          'shows the abbreviations common in Edison Format with the English and German card name; a click opens the card.</p>'
          '<p>The abbreviations work in the <b>card search</b> (tab “Search”, the card comes first), in the <b>FAQ '
          'search</b> (all interactions with that card, plus questions that use the abbreviation) and in the FAQ filter '
          '“Must include specific card(s)”.</p>'
          + tabelle(['Abbreviation', 'Card (English)', 'Card (German)'])
          + ('<ul>' + ''.join(f'<li>{esc(e)}</li>' for _, e in hw) + '</ul>' if hw else ''))
    de = ('<p>Kartennamen werden beim Spielen oft abgekürzt, meist mit den Anfangsbuchstaben des <b>englischen</b> '
          'Namens (MST = <b>M</b>ystical <b>S</b>pace <b>T</b>yphoon, deutsch „Mystischer Raum-Taifun“). Auch deutsche '
          'Spieler verwenden diese englischen Kürzel. Die Liste zeigt die im Edison-Format üblichen Kürzel mit englischem '
          'und deutschem Kartennamen; ein Klick öffnet die Karte.</p>'
          '<p>Die Kürzel funktionieren in der <b>Kartensuche</b> (Reiter „Suche“, die Karte steht dann oben), in der '
          '<b>FAQ-Suche</b> (alle Interaktionen mit dieser Karte, dazu Fragen, in denen das Kürzel steht) und im FAQ-Filter '
          '„Muss bestimmte Karte(n) enthalten“.</p>'
          + tabelle(['Kürzel', 'Karte (Englisch)', 'Karte (Deutsch)'])
          + ('<ul>' + ''.join(f'<li>{esc(d)}</li>' for d, _ in hw) + '</ul>' if hw else ''))
    return en, de


def einsetzen(topics, thema):
    """Thema ersetzen oder vor "original-documents" einfügen (Reihenfolge im Menü macht index.html: A bis Z)."""
    topics[:] = [t for t in topics if t.get('id') != thema['id']]
    i = next((k for k, t in enumerate(topics) if t.get('id') == 'original-documents'), len(topics))
    topics.insert(i, thema)


def thema_schreiben(karten_en):
    karten_de = daten.lesen('cards-de.js')[1]['EDCARDS_DE']
    h_en, h_de = thema_bauen(karten_en, karten_de)
    w_en = daten.lesen('faq-en.js')[1]['EDRULES']
    einsetzen(w_en['topics'], {'id': THEMA, 't': 'Card Abbreviations', 'h': h_en, 'src': '', 'old': 0, 'tags': []})
    daten.schreiben('faq-en.js', {'EDRULES': w_en})
    w_de = daten.lesen('faq-de.js')[1]['EDRULES_DE']
    einsetzen(w_de['topics'], {'id': THEMA, 'td': 'Kartenkürzel', 'hd': h_de})
    daten.schreiben('faq-de.js', {'EDRULES_DE': w_de})


if __name__ == '__main__':
    main()
