"""Wiederkehrende Schreibfehler in den deutschen Texten finden (nur ein Hinweis, ändert nichts).

Prüft alle deutschen Texte (data/js/cards-de.js, faq-de.js: Rulings, Kartentexte, PSCT, FAQ, Regelthemen) auf:
  doppelt    zwei oder mehr Leerzeichen mitten im Text ("Karte  auf")
  zeichen    Leerzeichen vor Komma, Semikolon oder Doppelpunkt ("Karte , die")
  gerade     gerade Anführungszeichen "…" statt „…“ (außerhalb von HTML-Tags)
  en-name    englischer Kartenname in „…“, obwohl die Karte einen deutschen Namen hat
und in allen Texten (auch Englisch) auf
  http       Links mit http:// statt https:// (außer alten Foren in ALT_HTTP, die es nur noch so gibt; die alte Adresse
             in einer Archivkopie wie https://web.archive.org/web/2008…/http://… zählt nicht)

Läuft in der Action "Seite testen" als eigener Job "Texte prüfen". Er hält nichts auf: Die Seite wird trotzdem
veröffentlicht. Gewollte Stellen kommen in ERLAUBT (Ort wie in der Ausgabe + Prüfung).
Aufruf (im Hauptordner):  python3 -I tools/texte_pruefen.py      Exit 1, wenn es Funde gibt
Nur Python-Standardbibliothek.
"""

import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402

# Alte Foren, die es nur unter http:// gab (nicht mehr erreichbar, als Beleg in den Rulings belassen)
ALT_HTTP = ('http://duelistgroundz.com/',)

# Gewollte Stellen: (Ort, Prüfung). Ort wie in der Ausgabe, z. B. "Amazoness Archer: yDe[0]".
ERLAUBT = {
    # Satz über die Namensänderung: beide englischen Namen sind gemeint
    ('Amazoness Archer: yDe[0]', 'en-name'),
}


def texte(w):
    """(Ort, Text, deutsch?) für alle Texte."""
    for c in w['EDCARDS_DE']:
        for k, v in (c.get('page') or {}).items():
            if k != 'de':
                yield from _walk(v, f'{c.get("name")}: {k}', True)
    for c in w['EDCARDS']:
        for k, v in (c.get('page') or {}).items():
            yield from _walk(v, f'{c.get("name")}: {k}', False)
    for it in w['EDFAQ_DE'].get('items') or []:
        for k in ('qd', 'sd', 'ad'):
            if it.get(k):
                yield f'FAQ {it.get("i")}: {k}', it[k], True
    for it in w['EDFAQ'].get('items') or []:
        for k in ('q', 's', 'a'):
            if it.get(k):
                yield f'FAQ {it.get("i")}: {k}', it[k], False
    rd = w.get('EDRULES_DE') or {}
    if rd.get('introd'):
        yield 'Regeln: introd', rd['introd'], True
    for t in rd.get('topics') or []:
        for k in ('td', 'hd'):
            if t.get(k):
                yield f'Regel {t.get("id")}: {k}', t[k], True
    for t in (w.get('EDRULES') or {}).get('topics') or []:
        for k in ('t', 'h'):
            if t.get(k):
                yield f'Regel {t.get("id")}: {k}', t[k], False


def _walk(v, ort, de):
    if isinstance(v, str):
        yield ort, v, de
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from _walk(x, f'{ort}[{i}]', de)


def stuecke(s):
    """Textstücke zwischen den HTML-Tags, Zeile für Zeile, mit aufgelösten &amp; usw."""
    for teil in re.split(r'<[^>]*>', s):
        for zeile in html.unescape(teil).split('\n'):
            yield zeile


def pruefen(w):
    en_namen = {}
    for e, d in zip(w['EDCARDS'], w['EDCARDS_DE']):
        p, dp = e.get('page') or {}, d.get('page') or {}
        if p.get('en') and dp.get('de') and dp['de'] != p['en'] and len(p['en']) >= 5:
            en_namen[p['en']] = dp['de']
    funde = []

    def fund(ort, art, stelle):
        if (ort, art) not in ERLAUBT:
            funde.append((ort, art, stelle))

    for ort, s, de in texte(w):
        for m in re.finditer(r'(?<![/\w])http://[^\s"\'<>]+', s):
            if not m.group(0).startswith(ALT_HTTP):
                fund(ort, 'http', m.group(0))
        if not de:
            continue
        gesehen = set()
        for z in stuecke(s):
            for art, muster in (('doppelt', r'\S {2,}\S'), ('zeichen', r'\w [,;:](?=\s|$)'), ('gerade', r'"')):
                m = re.search(muster, z)
                if m and art not in gesehen:
                    gesehen.add(art)
                    fund(ort, art, z[max(0, m.start() - 30):m.end() + 30])
            for m in re.finditer(r'„([^„“]{2,80})“', z):
                if m.group(1) in en_namen and 'en-name' not in gesehen:
                    gesehen.add('en-name')
                    fund(ort, 'en-name', f'„{m.group(1)}“ → „{en_namen[m.group(1)]}“')
    return funde


def main():
    try:
        w, _ = daten.alle_pruefen()
    except daten.DatenFehler as e:
        print(f'Fehler: {e}', file=sys.stderr)
        sys.exit(1)
    funde = pruefen(w)
    gh = os.environ.get('GITHUB_ACTIONS')
    for ort, art, stelle in funde:
        z = f'{ort} [{art}]: {stelle}'
        print(f'::warning::{z}' if gh else z)
    if funde:
        print(f'{len(funde)} Fundstellen. Bitte korrigieren oder, wenn gewollt, in ERLAUBT (tools/texte_pruefen.py) eintragen.')
        sys.exit(1)
    print('Texte in Ordnung: keine doppelten Leerzeichen, geraden Anführungszeichen, http-Links oder englischen Namen.')


if __name__ == '__main__':
    main()
