"""Gemeinsame Hilfen fuer die Werkzeuge in tools/: Datendateien in data/js lesen, pruefen und schreiben.

Jede Datendatei besteht aus einem Kopfkommentar und einer oder mehreren Zuweisungen der Form
    window.NAME=<JSON>;
jeweils am Zeilenanfang. index.html liest dieselben Zuweisungen; das Notfall-Ladefenster der Seite liest sie als JSON,
ohne etwas auszufuehren. Nur Python-Standardbibliothek (laeuft auch in der GitHub Action ohne Installation).
"""

import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = os.path.join(ROOT, 'data', 'js')

# Datei -> erwartete Variablen in dieser Reihenfolge
DATEIEN = {
    'cards-en.js': ['EDCARDS'],
    'cards-de.js': ['EDCARDS_DE'],
    'faq-en.js': ['EDFAQ', 'EDRULES'],
    'faq-de.js': ['EDFAQ_DE', 'EDRULES_DE'],
}
ZUWEISUNG = re.compile(r'^window\.(ED[A-Z_]+)=', re.M)


class DatenFehler(Exception):
    pass


def kopf_ok(kopf):
    """Vor der ersten Zuweisung (Dateikopf) nur Leerraum und Kommentare: Die Seite laedt die Datei mit <script src>,
    Code im Kopf wuerde also ausgefuehrt, ohne dass ihn die JSON-Pruefung sieht. (Schleife statt regulaerem Ausdruck,
    der bei vielen Leerzeichen sehr langsam wuerde.)"""
    s = kopf.lstrip('\ufeff')
    while True:
        s = s.lstrip()
        if not s:
            return True
        if s.startswith('/*'):
            e = s.find('*/', 2)
            if e < 0:
                return False
            s = s[e + 2:]
        elif s.startswith('//'):
            e = s.find('\n')
            s = '' if e < 0 else s[e + 1:]
        else:
            return False

# HTML in den Texten: Die Seite zeigt Rulings, Errata und Regeltexte als HTML an (innerHTML). Erlaubt sind nur die
# Tags und Attribute, die die Daten heute brauchen; Ereignisse (onerror=, onclick= …), <script>, <img>, <iframe> usw.
# und Links mit javascript:/data: werden abgelehnt. Neue Tags oder Attribute hier eintragen, wenn sie wirklich noetig sind.
HTML_TAGS = {'a', 'b', 'br', 'code', 'div', 'em', 'h2', 'h3', 'h4', 'hr', 'li', 'ol', 'p', 'span', 'strong', 'table', 'tbody',
             'td', 'th', 'thead', 'tr', 'u', 'ul'}
HTML_ATTR = {'class', 'data-n', 'href', 'rel', 'role', 'style', 'target'}
TAG = re.compile(r'<[\s/]*([a-zA-Z][^\s/>]*)([^>]*)>?')
ATTR = re.compile(r'([^\s"\'>/=]+)(?:\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+))?')


def html_fehler(s):
    """Erster unerlaubter Teil in einem Text als kurze Beschreibung, sonst None."""
    if '<' not in s:
        return None
    for m in TAG.finditer(s):
        tag = m.group(1).lower()
        if tag not in HTML_TAGS:
            return f'Tag <{tag}>'
        for a in ATTR.finditer(m.group(2)):
            name = a.group(1).lower()
            if name not in HTML_ATTR:
                return f'Attribut {name}= in <{tag}>'
            if name == 'href':
                wert = html.unescape((a.group(2) or '').strip('"\''))
                wert = re.sub(r'[\x00-\x20]', '', wert).lower()
                if re.match(r'[a-z][a-z0-9+.-]*:', wert) and not wert.startswith(('https:', 'http:')):
                    return f'Link href="{wert[:40]}"'
    return None


def html_pruefen(wert, ort):
    """Prueft alle Texte in wert (auch in Listen und Objekten) mit html_fehler; wirft DatenFehler mit Fundort."""
    if isinstance(wert, str):
        f = html_fehler(wert)
        if f:
            raise DatenFehler(f'{ort}: {f} ist in den Daten nicht erlaubt (die Seite zeigt den Text als HTML). '
                              f'Erlaubt sind nur einfache Tags wie <ul>, <li>, <a href="https://…">, <strong>.')
    elif isinstance(wert, list):
        for x in wert:
            html_pruefen(x, ort)
    elif isinstance(wert, dict):
        for x in wert.values():
            html_pruefen(x, ort)


def teile(text, datei='?'):
    """Zerlegt den Dateitext: (kopf, [(name, start, ende)]) mit start/ende = Bereich des JSON-Texts (ohne ';')."""
    treffer = list(ZUWEISUNG.finditer(text))
    if not treffer:
        raise DatenFehler(f'{datei}: keine Zeile "window.ED…=" gefunden.')
    teile_ = []
    for k, m in enumerate(treffer):
        ende = treffer[k + 1].start() if k + 1 < len(treffer) else len(text)
        roh = text[m.end():ende]
        stumpf = roh.rstrip()
        if stumpf.endswith(';'):
            stumpf = stumpf[:-1]
        teile_.append((m.group(1), m.end(), m.end() + len(stumpf)))
    return text[:treffer[0].start()], teile_


def lesen(datei):
    """Liest data/js/<datei>: (text, {name: wert}). Wirft DatenFehler mit Zeilenangabe, wenn das JSON kaputt ist."""
    pfad = os.path.join(JS, datei)
    if not os.path.exists(pfad):
        raise DatenFehler(f'data/js/{datei} fehlt.')
    with open(pfad, encoding='utf-8', newline='') as f:
        text = f.read()
    kopf, stuecke = teile(text, datei)
    if not kopf_ok(kopf):
        zeile = kopf.count('\n') + 1
        raise DatenFehler(f'data/js/{datei}: vor der ersten Zeile "window.ED…=" steht etwas anderes als Kommentare '
                          f'(bis Zeile {zeile}). Dort darf nur ein /* Kommentar */ stehen, kein Code.')
    werte = {}
    for name, a, b in stuecke:
        try:
            werte[name] = json.loads(text[a:b])
        except json.JSONDecodeError as e:
            zeile = text[:a + e.pos].count('\n') + 1
            raise DatenFehler(
                f'data/js/{datei}, Zeile {zeile}: {e.msg}. Häufigste Ursache: ein gerades Anführungszeichen " ohne \\ davor '
                f'oder ein fehlendes/zusätzliches Komma.') from None
    erwartet = DATEIEN.get(datei)
    if erwartet and list(werte) != erwartet:
        raise DatenFehler(f'data/js/{datei}: erwartet {", ".join("window." + n for n in erwartet)}, gefunden '
                          f'{", ".join("window." + n for n in werte) or "nichts"}.')
    return text, werte


def dumps(wert):
    """So sind Kartenliste und Regelthemen formatiert (ein Feld pro Zeile, Tabs)."""
    return json.dumps(wert, ensure_ascii=False, indent='\t')


def schreiben(datei, aenderungen):
    """Ersetzt in data/js/<datei> die Zuweisungen aus {name: neuer_wert}; alles andere bleibt Byte fuer Byte gleich.
    Nur fuer Bereiche, die schon im dumps()-Format stehen (EDCARDS*, EDRULES*), sonst DatenFehler."""
    pfad = os.path.join(JS, datei)
    text, werte = lesen(datei)
    _, stuecke = teile(text, datei)
    for name, a, b in reversed(stuecke):
        if name not in aenderungen:
            continue
        if dumps(werte[name]) != text[a:b]:
            raise DatenFehler(f'data/js/{datei}: window.{name} ist anders formatiert, automatisch schreiben würde alles umformatieren.')
        text = text[:a] + dumps(aenderungen[name]) + text[b:]
    with open(pfad, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    lesen(datei)  # gleich wieder pruefen


def alle_pruefen():
    """Liest alle vier Dateien und prueft, dass sie zusammenpassen. Gibt (werte, hinweise) zurueck."""
    w, hinweise = {}, []
    for d in DATEIEN:
        w.update(lesen(d)[1])
    en, de = w['EDCARDS'], w['EDCARDS_DE']
    if not isinstance(en, list) or not isinstance(de, list):
        raise DatenFehler('EDCARDS und EDCARDS_DE müssen Listen sein.')
    if len(en) != len(de):
        raise DatenFehler(f'cards-en.js hat {len(en)} Karten, cards-de.js {len(de)}: beide müssen gleich viele haben.')
    for i, (a, b) in enumerate(zip(en, de)):
        if not isinstance(a, dict) or not isinstance(b, dict) or a.get('name') != b.get('name'):
            raise DatenFehler(f'Karte {i + 1}: "name" in cards-en.js ({a.get("name") if isinstance(a, dict) else a!r}) und '
                              f'cards-de.js ({b.get("name") if isinstance(b, dict) else b!r}) passt nicht zusammen.')
        if not isinstance(a.get('page'), dict) or not a['page'].get('en'):
            raise DatenFehler(f'cards-en.js, Karte "{a.get("name")}": "page" mit "en" fehlt.')
    for n in ('EDFAQ', 'EDFAQ_DE'):
        if not isinstance(w[n].get('items'), list):
            raise DatenFehler(f'window.{n}: "items" fehlt.')
    # Pflichtfelder je FAQ und Regelthema: fehlt eines, bleiben FAQ und Regeln im Browser leer
    for k, it in enumerate(w['EDFAQ']['items'], 1):
        if not isinstance(it, dict) or not isinstance(it.get('i'), str) or not it['i']:
            raise DatenFehler(f'faq-en.js, FAQ Nr. {k}: "i" (ID) fehlt.')
        for feld, typ in (('t', list), ('c', list), ('q', str), ('s', str), ('a', str)):
            if not isinstance(it.get(feld), typ):
                raise DatenFehler(f'faq-en.js, FAQ {it["i"]}: "{feld}" fehlt oder ist kein(e) {"Liste" if typ is list else "Text"}.')
    for t in w['EDRULES'].get('topics', []):
        for feld, typ in (('t', str), ('h', str), ('tags', list)):
            if not isinstance(t.get(feld), typ):
                raise DatenFehler(f'faq-en.js, Regelthema "{t.get("id")}": "{feld}" fehlt.')
    ids = [t.get('id') for t in w['EDRULES'].get('topics', [])]
    if len(ids) != len(set(ids)) or not all(ids):
        raise DatenFehler('window.EDRULES: jedes Regelthema braucht eine eigene "id".')
    # HTML in allen Texten (Karten je Name, FAQ je ID, Regelthemen je id)
    for name, datei in (('EDCARDS', 'cards-en.js'), ('EDCARDS_DE', 'cards-de.js')):
        for c in w[name]:
            html_pruefen(c, f'{datei}, Karte "{c.get("name")}"')
    for name, datei in (('EDFAQ', 'faq-en.js'), ('EDFAQ_DE', 'faq-de.js')):
        html_pruefen({k: v for k, v in w[name].items() if k != 'items'}, f'{datei}, window.{name}')
        for it in w[name]['items']:
            html_pruefen(it, f'{datei}, FAQ {it.get("i") if isinstance(it, dict) else "?"}')
    for name, datei in (('EDRULES', 'faq-en.js'), ('EDRULES_DE', 'faq-de.js')):
        for t in w[name].get('topics', []):
            html_pruefen(t, f'{datei}, Regelthema "{t.get("id")}"')
        html_pruefen({k: v for k, v in w[name].items() if k != 'topics'}, f'{datei}, window.{name}')
    fehlt = set(ids) - {t.get('id') for t in w['EDRULES_DE'].get('topics', [])}
    if fehlt:
        hinweise.append('Regelthemen ohne deutsche Fassung: ' + ', '.join(sorted(fehlt)))
    return w, hinweise


if __name__ == '__main__':
    # Nur pruefen, nichts schreiben:  python3 -I tools/daten.py
    import sys
    try:
        werte, hinw = alle_pruefen()
    except DatenFehler as e:
        print(f'::error::{e}' if os.environ.get('GITHUB_ACTIONS') else f'FEHLER: {e}')
        sys.exit(1)
    for h in hinw:
        print('Hinweis:', h)
    print(f'Daten in Ordnung: {len(werte["EDCARDS"])} Karten, {len(werte["EDFAQ"]["items"])} FAQs, '
          f'{len(werte["EDRULES"]["topics"])} Regelthemen.')
