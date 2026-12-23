"""Vorschau je Karte beim Teilen: kleine Weiterleitungsseiten k/<name>/index.html, eine je Karte.

Ein Link wie https://rulings.speedy-tools.info/#Judgment%20Dragon zeigt in WhatsApp, Discord oder Telegram nur die
allgemeine Vorschau der Startseite, weil der Teil nach "#" nie beim Server ankommt. Deshalb gibt es je Karte eine
eigene kleine Seite (z. B. k/judgment-dragon/) mit Titel und Beschreibung der Karte für die Vorschau. Wer den Link
öffnet, wird sofort zur Karte auf der Startseite weitergeleitet (#Judgment%20Dragon). Der Knopf "Link teilen" in jeder
Karte nimmt auf der eigenen Domain diese Adresse.

Die Seiten werden NICHT ins Repository gespeichert: Die Action "Seite veröffentlichen" erzeugt sie bei jedem
Veröffentlichen frisch aus data/js/cards-en.js und cards-de.js und packt sie mit ins Paket für GitHub Pages.

Aufruf (im Hauptordner):
    python3 -I tools/vorschau_seiten.py            schreibt den Ordner k/ (vorher gelöscht, nur wenn von diesem Skript)
    python3 -I tools/vorschau_seiten.py --ziel D   schreibt nach D/k/
    python3 -I tools/vorschau_seiten.py --pruefen  erzeugt alles in einem leeren Zwischenordner und prüft nur
Ordnernamen: englischer Kartenname klein, Akzente weg, alles außer a-z und 0-9 wird "-" (gleiche Regel wie slug() in
index.html). Zwei Karten mit demselben Ordnernamen sind ein Fehler (Exit 1). Nur Python-Standardbibliothek.
"""

import argparse
import html
import json
import os
import re
import shutil
import sys
import tempfile
import unicodedata
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

ROOT = daten.ROOT
MARKE = 'tools/vorschau_seiten.py'
BANN = ['Verboten', 'Limitiert', 'Semi-limitiert', 'Im Format nicht erlaubt']
BANN_EN = ['Forbidden', 'Limited', 'Semi-Limited', 'Not allowed']


def site():
    """https-Adresse der Seite aus der Datei CNAME (eigene Domain), sonst die bekannte Adresse."""
    try:
        with open(os.path.join(ROOT, 'CNAME'), encoding='utf-8') as f:
            d = f.read().strip()
    except OSError:
        d = ''
    return 'https://' + (d or 'rulings.speedy-tools.info') + '/'


def slug(name):
    """Wie slug() in index.html: klein, Akzente weg, alles außer a-z0-9 wird "-", "-" am Rand weg."""
    s = unicodedata.normalize('NFKD', name.lower())
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def eng(s):
    """Vergleichsform eines Namens (ungefähr wie tight() in index.html)."""
    s = unicodedata.normalize('NFKD', str(s or '').lower().replace('ß', 'ss'))
    return re.sub(r'[^0-9a-z]', '', ''.join(ch for ch in s if not unicodedata.combining(ch)))


def karten():
    """Alle Karten (page) mit deutschem Namen (wie mergeDE() in index.html: gleiche Position, sonst gleicher Name) und
    der Zahl ihrer FAQs (wie faqDone() in index.html: Kartennamen der FAQ über den englischen Namen oder page.nn)."""
    en = daten.lesen('cards-en.js')[1]['EDCARDS']
    de = daten.lesen('cards-de.js')[1]['EDCARDS_DE']
    faq = daten.lesen('faq-en.js')[1]['EDFAQ']
    nach_name = {d.get('name'): d for d in de}
    out = []
    for i, e in enumerate(en):
        p = e.get('page')
        if not p or not p.get('en'):
            continue
        d = de[i] if i < len(de) and de[i].get('name') == e.get('name') else nach_name.get(e.get('name'), {})
        dp = d.get('page') or {}
        out.append(dict(p, de=dp.get('de') or p.get('de') or '', nfaq=0))
    namen = {}
    for c in out:
        namen[eng(c['en'])] = c
        if c.get('nn'):
            namen[eng(c['nn'])] = c
    for it in faq.get('items') or []:
        for c in {id(namen[eng(n)]): namen[eng(n)] for n in it.get('c') or [] if eng(n) in namen}.values():
            c['nfaq'] += 1
    return out


def beschreibung(c):
    teile = []
    if c.get('r') or c.get('er'):
        teile.append('edisonformat.com')
    if c.get('nr') or c.get('np'):
        teile.append('edisonformat.net')
    if c.get('nfaq'):
        n = c['nfaq']
        teile.append(f'{n} FAQ' + ('s' if n != 1 else ''))
    name = c['de'] if c.get('de') and c['de'] != c['en'] else c['en']
    s = f'Alle Edison-Format-Rulings zu „{name}“ auf Deutsch und Englisch'
    s += (' (' + ', '.join(teile) + ').') if teile else '.'
    b = c.get('b')
    if isinstance(b, int) and 0 <= b < len(BANN):
        s += f' Edison-Bannliste: {BANN[b]} · {BANN_EN[b]}.'
    return s


def seite(c, s, url):
    en = c['en']
    de = c.get('de') if c.get('de') and c.get('de') != en else ''
    titel = en + (f' ({de})' if de else '') + ' – Edison-Format Rulings'
    ziel = '../../#' + urllib.parse.quote(en, safe="!*'()")
    e = lambda x: html.escape(x, quote=True)  # noqa: E731
    js = json.dumps(ziel).replace('<', '\\u003c')
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titel)}</title>
<meta property="og:type" content="website">
<meta property="og:site_name" content="YGO Edison Rulings">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(beschreibung(c))}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(s)}data/img/preview.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="de_DE">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../../data/img/favicon.svg" type="image/svg+xml">
<meta http-equiv="refresh" content="0; url={e(ziel)}">
<script>location.replace({js});</script>
</head>
<body>
<p><a href="{e(ziel)}">{e(en)} – zur Karte · open the card</a></p>
</body>
</html>
'''


def erzeugen(ziel):
    """Schreibt ziel/k/... und gibt die Zahl der Seiten zurück. Wirft DatenFehler bei doppelten Ordnernamen."""
    s = site()
    k = os.path.join(ziel, 'k')
    if os.path.exists(k):
        marke = os.path.join(k, 'index.html')
        ok = os.path.isfile(marke) and MARKE in open(marke, encoding='utf-8').read()
        if not ok:
            raise daten.DatenFehler(f'{k} gibt es schon und stammt nicht von {MARKE}; bitte von Hand prüfen.')
        shutil.rmtree(k)
    os.makedirs(k)
    gesehen = {}
    for c in karten():
        sl = slug(c['en'])
        if not sl:
            raise daten.DatenFehler(f'Kein Ordnername für „{c["en"]}“ (keine Buchstaben a-z oder Ziffern).')
        if sl in gesehen:
            raise daten.DatenFehler(f'Gleicher Ordnername k/{sl}/ für „{gesehen[sl]}“ und „{c["en"]}“.')
        gesehen[sl] = c['en']
        os.makedirs(os.path.join(k, sl))
        with open(os.path.join(k, sl, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(seite(c, s, s + 'k/' + sl + '/'))
    # k/ selbst: zur Startseite (und Marke, dass der Ordner von diesem Skript stammt)
    with open(os.path.join(k, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<!doctype html>\n<!-- erzeugt von ' + MARKE + ' -->\n<meta charset="utf-8">\n'
                '<meta http-equiv="refresh" content="0; url=../">\n<title>Edison-Format – Individual Card Rulings</title>\n'
                '<a href="../">Edison-Format – Individual Card Rulings</a>\n')
    return len(gesehen)


def main():
    ap = argparse.ArgumentParser(description='Vorschauseiten je Karte (k/<name>/) erzeugen.')
    ap.add_argument('--ziel', default=ROOT, help='Ordner, in den k/ geschrieben wird (Standard: Hauptordner)')
    ap.add_argument('--pruefen', action='store_true', help='nur in einem Zwischenordner erzeugen und prüfen')
    a = ap.parse_args()
    try:
        if a.pruefen:
            with tempfile.TemporaryDirectory() as t:
                n = erzeugen(t)
            print(f'Vorschauseiten in Ordnung: {n} Karten, alle Ordnernamen verschieden.')
        else:
            n = erzeugen(a.ziel)
            print(f'{n} Vorschauseiten geschrieben: {os.path.join(a.ziel, "k")}')
    except daten.DatenFehler as e:
        print(f'::error::{e}' if os.environ.get('GITHUB_ACTIONS') else f'Fehler: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
