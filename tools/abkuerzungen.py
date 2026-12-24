"""Abkürzungen der Community je Karte (Feld page.ab in data/js/cards-en.js), damit die Suche z. B. "MST" oder "LADD" findet.
Dazu das Regelthema "Kartenkürzel & Sets" / "Card Abbreviations & Sets" (id card-abbreviations) in data/js/faq-en.js und
faq-de.js mit zwei Abschnitten: "Kartenkürzel" (Tabelle aller Kürzel mit englischem und deutschem Kartennamen, Kartenlinks,
von A bis Z; baut dieses Skript) und "Legale Sets" (baut tools/legale_sets.py). Jedes der beiden Skripte erneuert nur
seinen Abschnitt und übernimmt den anderen aus dem vorhandenen Thema. Bis 24.12.2026 waren es zwei Themen; das frühere
Thema "legal-sets" wird beim Schreiben entfernt, alte Links darauf leitet index.html (RALT) hierher um.

Aufruf (im Hauptordner):  python3 -I tools/abkuerzungen.py

Die Liste unten ist von Hand gepflegt. Grundlage: Kürzel, die in den FAQs von edisonrulings.org vorkommen (dort jeweils
zusammen mit der Karte genannt), dazu verbreitete Kürzel der Edison-Community. Ein Kürzel darf zu mehreren Karten gehören.
Kürzel, die schon am Anfang des Kartennamens stehen (DNA, DDR), braucht es nicht. Zum Ändern: Liste anpassen, Skript
laufen lassen, Seite prüfen und hochladen. Das Skript bricht ab, wenn ein Kartenname nicht (mehr) passt.
"""

import html
import json
import os
import re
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
    thema_schreiben(kuerzel=kuerzel_bauen(karten, daten.lesen('cards-de.js')[1]['EDCARDS_DE']))
    print(f'Abkürzungen: {len(LISTE)} Kürzel für {len(soll)} Karten, {neu} Karten neu oder geändert. '
          f'Regelthema „{TITEL[1]}“ ({THEMA}) geschrieben.')


THEMA = 'card-abbreviations'
ALT_SETS = 'legal-sets'  # früheres eigenes Thema "Legale Sets", jetzt Abschnitt dieses Themas
TITEL = ('Card Abbreviations & Sets', 'Kartenkürzel & Sets')  # (Englisch, Deutsch); Nutzerwunsch 24.12.2026
SETS_URL = 'https://www.edisonformat.com/legal-sets.html'
ER_URL = 'https://edisonrulings.org/'
# Eigenes FAQ-Thema "Legale Sets" (nicht von edisonrulings.org, Nutzerwunsch 24.12.2026): FAQs dazu, welche Karten und
# Produkte im Edison-Format erlaubt sind (Stichtag, Reprints, Promos, einzelne Karten). Knopf im Thema "Kartenkürzel & Sets".
FAQ_TAG = 'legal-sets'
FAQ_TAG_NAME = ('Legal Sets', 'Legale Sets')  # (Englisch, Deutsch)
FAQ_SETS = ['iae', 'itp', 'i26r', 'i2ef', 'i485', 'i1sr', 'i1tb', 'i209', 'i1h4', 'i1go', 'i1hh', 'i1p5', 'i21f', 'i225',
            'i2ac', 'i2ln', 'i4i6', 'i4u3', 'i50j', 'i60m', 'ion']


def _a(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


# Einleitung, Abschnittsüberschriften (an ihnen trennt das Skript das Thema wieder in seine zwei Teile) und
# Quellenzeile am Ende jedes Abschnitts, je Sprache
TEXTE = {
    'en': {
        'einl': '<p>Two lists for quick reference: the <b>card abbreviations</b> common in Edison Format (e.g. MST) and '
                'all <b>legal sets</b> with their set code (e.g. LOB).</p>',
        'h3': ('<h3>Card Abbreviations</h3>', '<h3>Legal Sets</h3>'),
        'quelle': ('<p>Source for the Card Abbreviations section: this site’s own list (abbreviations from the '
                   + _a(ER_URL, 'edisonrulings.org') + ' FAQs and the Edison community)</p>',
                   '<p>Source for the Legal Sets section: ' + _a(SETS_URL, 'edisonformat.com – Legal Sets') + '</p>'),
    },
    'de': {
        'einl': '<p>Zwei Listen zum Nachschlagen: die im Edison-Format üblichen <b>Kartenkürzel</b> (z. B. MST) und alle '
                '<b>legalen Sets</b> mit ihrem Set-Code (z. B. LOB).</p>',
        'h3': ('<h3>Kartenkürzel</h3>', '<h3>Legale Sets</h3>'),
        'quelle': ('<p>Quelle für den Abschnitt Kartenkürzel: eigene Liste dieser Seite (Kürzel aus den FAQs von '
                   + _a(ER_URL, 'edisonrulings.org') + ' und der Edison-Community)</p>',
                   '<p>Quelle für den Abschnitt Legale Sets: ' + _a(SETS_URL, 'edisonformat.com – Legal Sets') + '</p>'),
    },
}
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


def kuerzel_bauen(karten_en, karten_de):
    """HTML des Abschnitts "Kartenkürzel" auf Englisch und Deutsch: Tabelle Kürzel | englischer Name | deutscher Name."""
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


def zusammen(lang, kuerzel, sets):
    """Ganzes Thema in einer Sprache: Einleitung, Abschnitt Kartenkürzel, Abschnitt Legale Sets (je mit Quellenzeile)."""
    x = TEXTE[lang]
    return x['einl'] + x['h3'][0] + kuerzel + x['quelle'][0] + x['h3'][1] + sets + x['quelle'][1]


def teile(lang, h):
    """Umkehrung von zusammen(): (Kartenkürzel, Legale Sets) ohne Überschriften und Quellenzeilen, sonst None."""
    x = TEXTE[lang]
    if not h or h.count(x['h3'][0]) != 1 or h.count(x['h3'][1]) != 1:
        return None
    a, b = h.index(x['h3'][0]), h.index(x['h3'][1])
    k, s = h[a + len(x['h3'][0]):b], h[b + len(x['h3'][1]):]
    if not (a < b and k.endswith(x['quelle'][0]) and s.endswith(x['quelle'][1])):
        return None
    return k[:-len(x['quelle'][0])], s[:-len(x['quelle'][1])]


def sets_alt(h):
    """Text des früheren Themas "Legale Sets": dessen Unterüberschriften werden im Abschnitt zu h4."""
    return re.sub(r'<(/?)h3>', r'<\1h4>', h)


def thema_schreiben(kuerzel=None, sets=None):
    """Thema "Kartenkürzel & Sets" schreiben. kuerzel bzw. sets = (Englisch, Deutsch) erneuert diesen Abschnitt;
    fehlt einer, wird er aus dem vorhandenen Thema übernommen (Kartenkürzel notfalls neu aus LISTE gebaut, Legale Sets
    notfalls aus dem früheren Thema "legal-sets"). Ohne Legale Sets bricht das Skript ab, statt sie zu verlieren."""
    w_en = daten.lesen('faq-en.js')[1]['EDRULES']
    w_de = daten.lesen('faq-de.js')[1]['EDRULES_DE']
    neu = {}
    for i, (lang, w, feld) in enumerate((('en', w_en, 'h'), ('de', w_de, 'hd'))):
        alt = {t.get('id'): t.get(feld) for t in w['topics']}
        vorh = teile(lang, alt.get(THEMA))
        k = kuerzel[i] if kuerzel else vorh[0] if vorh else None
        if k is None:
            k = kuerzel_bauen(daten.lesen('cards-en.js')[1]['EDCARDS'], daten.lesen('cards-de.js')[1]['EDCARDS_DE'])[i]
        s = sets[i] if sets else vorh[1] if vorh else sets_alt(alt[ALT_SETS]) if alt.get(ALT_SETS) else None
        if s is None:
            sys.exit('FEHLER: Abschnitt „Legale Sets“ fehlt im Thema ' + THEMA + '. Erst tools/legale_sets.py laufen lassen.')
        neu[lang] = zusammen(lang, k, s)
    einsetzen(w_en['topics'], {'id': THEMA, 't': TITEL[0], 'h': neu['en'], 'src': '', 'old': 0, 'tags': [FAQ_TAG]})
    daten.schreiben('faq-en.js', {'EDRULES': w_en})
    einsetzen(w_de['topics'], {'id': THEMA, 'td': TITEL[1], 'hd': neu['de']})
    daten.schreiben('faq-de.js', {'EDRULES_DE': w_de})
    faq_thema()


def faq_thema():
    """FAQ-Thema "Legale Sets": Eintrag in den Themenlisten (EDFAQ.tags, EDFAQ_DE.tags) und genau die FAQs aus FAQ_SETS
    damit markieren. Die FAQ-Bereiche stehen eine FAQ je Zeile; geändert werden nur diese Zeilen (der Rest bleibt
    Byte für Byte gleich, damit die Zeilenangaben der Wochenprüfung stimmen)."""
    for datei, tags_kopf, neu in (('faq-en.js', '"tags":[', {'id': FAQ_TAG, 'label': FAQ_TAG_NAME[0]}),
                                  ('faq-de.js', '"tags":{', FAQ_TAG_NAME[1])):
        pfad = os.path.join(daten.JS, datei)
        with open(pfad, encoding='utf-8', newline='') as f:
            zeilen = f.read().split('\n')
        k = next(i for i, z in enumerate(zeilen) if z.startswith(tags_kopf))
        tags = json.loads(zeilen[k][len('"tags":'):].rstrip(','))
        if isinstance(tags, list):
            tags = [t for t in tags if t.get('id') != FAQ_TAG] + [neu]
        else:
            tags.pop(FAQ_TAG, None)
            tags[FAQ_TAG] = neu
        zeilen[k] = '"tags":' + json.dumps(tags, ensure_ascii=False) + ','
        if datei == 'faq-en.js':
            gefunden = set()
            for i, z in enumerate(zeilen):
                if not z.startswith('{"i": '):
                    continue
                komma = z.endswith(',')
                x = json.loads(z[:-1] if komma else z)
                soll = [t for t in x['t'] if t != FAQ_TAG] + ([FAQ_TAG] if x['i'] in FAQ_SETS else [])
                if x['i'] in FAQ_SETS:
                    gefunden.add(x['i'])
                if soll != x['t']:
                    x['t'] = soll
                    zeilen[i] = json.dumps(x, ensure_ascii=False) + (',' if komma else '')
            fehlt = [i for i in FAQ_SETS if i not in gefunden]
            if fehlt:
                sys.exit('FEHLER: FAQ ' + ', '.join(fehlt) + ' (FAQ_SETS) gibt es in faq-en.js nicht.')
        with open(pfad, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(zeilen))
        daten.lesen(datei)  # gleich wieder prüfen


def einsetzen(topics, thema):
    """Thema ersetzen oder vor "original-documents" einfügen (Reihenfolge im Menü macht index.html: A bis Z). Das
    frühere Thema "legal-sets" fällt dabei weg."""
    topics[:] = [t for t in topics if t.get('id') not in (thema['id'], ALT_SETS)]
    i = next((k for k, t in enumerate(topics) if t.get('id') == 'original-documents'), len(topics))
    topics.insert(i, thema)


if __name__ == '__main__':
    main()
