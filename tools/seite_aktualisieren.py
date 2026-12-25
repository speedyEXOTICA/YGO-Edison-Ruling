"""Neue Fassung der Seite fuer alle Besucher: Daten pruefen, VERSION in sw.js und Stand in index.html setzen.

Laeuft als GitHub Action "Seite aktualisieren" (.github/workflows/seite-aktualisieren.yml) nach jedem Hochladen von
index.html, sw.js oder Dateien in data/css, data/js, data/img, data/pdf. Lokal (im Hauptordner):
    python3 -I tools/seite_aktualisieren.py            pruefen und, wenn noetig, sw.js und index.html anpassen
    python3 -I tools/seite_aktualisieren.py --pruefen  nur pruefen; Exit 2, wenn VERSION nicht zum Inhalt passt
Exit 1 heisst immer: Fehler (Datendatei kaputt, Datei aus FILES fehlt, sw.js unlesbar). Die Action "Seite
veroeffentlichen" unterscheidet so "VERSION wird gleich gesetzt" (2) von "kaputt" (1).

Warum: sw.js legt die Seite im Browser ab (Offline, installierte App) und liefert sie danach aus diesem Speicher. Eine
neue Fassung holt der Browser nur, wenn sich sw.js aendert. Deshalb steht in sw.js eine VERSION, die aus dem Inhalt
aller Dateien der Liste FILES berechnet wird: Aendert sich eine davon, aendert sich die VERSION, und Besucher bekommen
beim naechsten Oeffnen die neue Fassung (Hinweis "Neue Version geladen"). Der Stand in der Fusszeile kommt aus
<meta name="ed-stand"> in index.html und wird dabei auf das heutige Datum (deutsche Zeit) gesetzt.
Nur Python-Standardbibliothek.
"""

import argparse
import datetime
import hashlib
import os
import re
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

ROOT = daten.ROOT
VERS = re.compile(r'^const VERSION = "([^"]*)";$', re.M)
STAND = re.compile(r'(<meta name="ed-stand" content=")([^"]*)(" />)')


def lies(pfad, binaer=False):
    with open(os.path.join(ROOT, pfad), 'rb' if binaer else 'r', **({} if binaer else {'encoding': 'utf-8', 'newline': ''})) as f:
        return f.read()


def schreib(pfad, text):
    with open(os.path.join(ROOT, pfad), 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def dateiliste(sw):
    m = re.search(r'const FILES = \[(.*?)\];', sw, re.S)
    if not m:
        raise daten.DatenFehler('sw.js: Liste "const FILES = [ … ];" nicht gefunden.')
    return re.findall(r'"([^"]+)"', m.group(1))


def version():
    """VERSION aus sw.js (mit VERSION = "dev") und allen Dateien aus FILES; der Stand in index.html zaehlt nicht mit."""
    sw = lies('sw.js')
    if not VERS.search(sw):
        raise daten.DatenFehler('sw.js: Zeile const VERSION = "…"; nicht gefunden.')
    h = hashlib.sha256(VERS.sub('const VERSION = "dev";', sw).encode('utf-8'))
    for f in dateiliste(sw):
        pfad = 'index.html' if f == './' else f
        if not os.path.isfile(os.path.join(ROOT, pfad)):
            raise daten.DatenFehler(f'sw.js nennt {pfad}, die Datei fehlt aber (sonst funktioniert der Offline-Speicher nicht).')
        inhalt = lies(pfad, True)
        if pfad == 'index.html':
            inhalt = STAND.sub(r'\g<1>\g<10>', inhalt.decode('utf-8')).encode('utf-8')
        h.update(f.encode('utf-8') + b'\0' + inhalt)
    return h.hexdigest()[:12]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--pruefen', action='store_true', help='nichts schreiben; Exit 2, wenn VERSION nicht passt (Exit 1 = Fehler)')
    a = ap.parse_args()
    try:
        _, hinweise = daten.alle_pruefen()
        neu = version()
    except daten.DatenFehler as e:
        print(f'::error::{e}' if os.environ.get('GITHUB_ACTIONS') else f'FEHLER: {e}')
        return 1
    for h in hinweise:
        print('Hinweis:', h)
    sw = lies('sw.js')
    alt = VERS.search(sw).group(1)
    if neu == alt:
        print(f'Daten in Ordnung, VERSION {alt} passt zum Inhalt.')
        return 0
    if a.pruefen:
        print(f'VERSION in sw.js ist {alt}, passend zum Inhalt wäre {neu}.')
        return 2
    html = lies('index.html')
    if not STAND.search(html):
        print('Hinweis: <meta name="ed-stand" …> fehlt in index.html, Stand nicht gesetzt.')
    heute = datetime.datetime.now(ZoneInfo('Europe/Berlin')).date().isoformat()
    schreib('index.html', STAND.sub(lambda m: m.group(1) + heute + m.group(3), html, count=1))
    schreib('sw.js', VERS.sub(f'const VERSION = "{neu}";', sw, count=1))
    print(f'Daten in Ordnung. Neue VERSION {neu} (vorher {alt}), Stand {heute}.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
