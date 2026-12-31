"""Datendatei je Karte für das eingebettete Ruling-Fenster: data/karte/<name>.js, eine je Karte.

Eingebettet (z. B. in der Duel Arena) zeigt die Seite nur eine Karte. Dafür alle vier Datendateien zu laden, dauert unnötig
lang. Darum gibt es je Karte eine kleine Datei mit denselben Variablen (EDCARDS, EDFAQ, EDRULES …), aber nur mit
  - der Karte selbst und ihren FAQs, vollständig,
  - den Karten, auf die ihre Texte verlinken, nur mit Namen und Kürzeln (für die Links),
  - den Namen der Regelthemen.
index.html baut daraus dieselbe Anzeige. Fehlt die Datei oder passt sie nicht, lädt index.html alle Daten wie sonst auch.
data/karte/_namen.js ordnet deutsche Namen, Kürzel und Passcodes dem Dateinamen zu.

Die Dateien werden NICHT ins Repository gespeichert: Die Action "Seite veröffentlichen" erzeugt sie jedes Mal frisch.

Aufruf (im Hauptordner):
    python3 -I tools/karten_einzeln.py --ziel D   schreibt nach D/data/karte/ (vorher gelöscht, nur wenn von diesem Skript)
    python3 -I tools/karten_einzeln.py --pruefen  erzeugt alles in einem leeren Zwischenordner und prüft nur
Dateinamen wie in tools/vorschau_seiten.py. Nur Python-Standardbibliothek.
"""

import argparse
import json
import os
import re
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daten  # noqa: E402
from vorschau_seiten import eng, slug  # noqa: E402

ROOT = daten.ROOT
MARKE = '/* erzeugt von tools/karten_einzeln.py */'
# Felder einer nur verlinkten Karte
KURZ = ('en', 'nn', 'al', 'ab', 't', 'g')
# Frühere Regelthemen, deren Inhalt jetzt bei einer Karte steht (RKARTE in index.html)
IMMER = ('Ryko, Lightsworn Hunter', 'Prohibition')
AUF = '„“”‚"\''
ZU = '“”‘"\''


def texte(x):
    """Alle Texte in x (Listen und Objekte rekursiv)."""
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for y in x:
            yield from texte(y)
    elif isinstance(x, dict):
        for y in x.values():
            yield from texte(y)


def namen_im_text(s):
    """Vergleichsformen von allem, was in s ein Kartenname in Anführungszeichen (linkify) oder in data-n="…" sein kann.
    Lieber zu viel: Was keine Karte ist, fällt danach weg."""
    s = s.replace('&#39;', "'").replace('&#x27;', "'").replace('&quot;', '"').replace('&amp;', '&')
    out = set()
    for m in re.finditer(r'data-n="([^"]+)"', s):
        out.add(eng(m.group(1)))
    for i, ch in enumerate(s):
        if ch not in AUF:
            continue
        n = 0
        for j in range(i + 1, min(len(s), i + 84)):
            if s[j] in ZU:
                k = eng(s[i + 1:j])
                out.add(k)
                if k.endswith('s'):
                    out.add(k[:-1])
                n += 1
                if n == 4:
                    break
    return out


def js(x):
    # U+2028/2029 sind in JSON erlaubt, in älterem JavaScript aber Zeilenumbrüche
    return json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')


def pakete():
    """Liefert (dateiname, inhalt) je Karte, zuletzt _namen."""
    en = daten.lesen('cards-en.js')[1]['EDCARDS']
    de = daten.lesen('cards-de.js')[1]['EDCARDS_DE']
    fw = daten.lesen('faq-en.js')[1]
    fd = daten.lesen('faq-de.js')[1]
    faq, regeln, faq_de, regeln_de = fw['EDFAQ'], fw['EDRULES'], fd['EDFAQ_DE'], fd['EDRULES_DE']
    items = faq['items']
    items_de = {x['i']: x for x in faq_de['items']}
    nummer = {it['i']: j for j, it in enumerate(items)}
    slugs = faq.get('slug') or {}
    nach_slug = {v: k for k, v in slugs.items()}

    karten = [i for i, e in enumerate(en) if e.get('page') and e['page'].get('en')]
    seite = {i: en[i]['page'] for i in karten}
    seite_de = {i: de[i].get('page') or {} for i in karten}
    # Vergleichsform -> Karten: über den Namen (Links) und über alles, wonach man genau suchen kann (Fenster)
    name, genau = {}, {}
    for i in karten:
        p, d = seite[i], seite_de[i]
        for n in (p['en'], d.get('de'), p.get('nn')):
            if n:
                name.setdefault(eng(n), set()).add(i)
        pc = en[i].get('passcode') or p.get('pc') or []
        for n in [p['en'], d.get('de')] + (p.get('ab') or []) + [str(x) for x in (pc if isinstance(pc, list) else [pc])]:
            if n and eng(n):
                genau.setdefault(eng(n), set()).add(i)
    kuerzel = {}
    for i in karten:
        for a in seite[i].get('ab') or []:
            kuerzel.setdefault(eng(a), set()).add(i)
    faqs = {i: [] for i in karten}
    for j, it in enumerate(items):
        for i in {i for n in it.get('c') or [] for i in name.get(eng(n), ()) if eng(n) in (
                eng(seite[i]['en']), eng(seite[i].get('nn')))}:
            faqs[i].append(j)

    themen = {'topics': [{'id': t['id'], 't': t.get('t', ''), 'tags': t.get('tags') or [], 'h': ''}
                         for t in regeln['topics']]}
    themen_de = {'topics': [{'id': t['id'], 'td': t.get('td', ''), 'hd': ''} for t in regeln_de['topics']]}
    immer = {i for n in IMMER for i in name.get(eng(n), ())}

    index, gesehen = {}, {}
    for i in karten:
        p = seite[i]
        s = slug(p['en'])
        if not s or s in gesehen:
            raise daten.DatenFehler(f'Dateiname für „{p["en"]}“ fehlt oder ist doppelt.')
        gesehen[s] = i
        # Passt der Name auch genau auf eine andere Karte, zeigt die Seite beide: dann ohne eigene Datei
        if genau[eng(p['en'])] != {i}:
            continue
        for k, v in genau.items():
            if v == {i} and k != eng(p['en']):
                index[k] = s
        eigene = [items[j] for j in faqs[i]]
        eigene_de = [items_de[it['i']] for it in eigene if it['i'] in items_de]
        alle = list(texte([p, seite_de[i], eigene, eigene_de]))
        dazu = set(immer)
        verweise = set()
        for t in alle:
            for k in namen_im_text(t):
                dazu |= name.get(k, set())
            for m in re.finditer(r'localhost:3000/cards/([^"#?]+)|edisonrulings\.org/\?i=([\w-]+)', t):
                if m.group(1) and m.group(1) in nach_slug:
                    dazu |= name.get(eng(nach_slug[m.group(1)]), set())
                elif m.group(2) in nummer:
                    verweise.add(nummer[m.group(2)])
        for it in eigene:
            for n in it.get('c') or []:
                dazu |= name.get(eng(n), set())
        # Kürzel, die mehrere Karten haben: alle, sonst wäre das Kürzel hier eindeutig und in der ganzen Seite nicht
        for k in list(dazu | {i}):
            for a in seite[k].get('ab') or []:
                dazu |= kuerzel[eng(a)]
        dazu.discard(i)
        reihe = sorted(dazu | {i})
        nr = sorted(set(faqs[i]) | verweise)
        meine = set(faqs[i])
        namen = [seite[k][f] for k in reihe for f in ('en', 'nn') if seite[k].get(f)]
        w = {
            'en': p['en'],
            'EDCARDS': [en[k] if k == i else {'name': en[k]['name'], 'page': {f: seite[k][f] for f in KURZ if f in seite[k]}}
                        for k in reihe],
            'EDCARDS_DE': [de[k] if k == i else {'name': de[k]['name'], 'page': {'de': seite_de[k].get('de', '')}}
                           for k in reihe],
            'EDFAQ': {'tags': faq['tags'], 'slug': {n: slugs[n] for n in namen if n in slugs},
                      'items': [items[j] if j in meine else {'i': items[j]['i'], 'c': [], 't': [], 'q': '', 's': '', 'a': ''}
                                for j in nr]},
            'EDFAQ_DE': {'tags': faq_de['tags'], 'items': eigene_de},
            'EDRULES': themen,
            'EDRULES_DE': themen_de,
        }
        yield s, MARKE + '\nwindow.ED_KARTE=' + js(w) + ';\n'
    yield '_namen', MARKE + '\nwindow.ED_KNAMEN=' + js(index) + ';\n'


def erzeugen(ziel):
    """Schreibt ziel/data/karte/... und gibt (Zahl der Karten, größte Datei in Bytes) zurück."""
    ordner = os.path.join(ziel, 'data', 'karte')
    if os.path.exists(ordner):
        m = os.path.join(ordner, '_namen.js')
        if not (os.path.isfile(m) and open(m, encoding='utf-8').read(len(MARKE)) == MARKE):
            raise daten.DatenFehler(f'{ordner} gibt es schon und stammt nicht von diesem Skript; bitte von Hand prüfen.')
        shutil.rmtree(ordner)
    os.makedirs(ordner)
    n = groesste = 0
    for s, t in pakete():
        with open(os.path.join(ordner, s + '.js'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(t)
        if s != '_namen':
            n += 1
            groesste = max(groesste, len(t.encode('utf-8')))
    return n, groesste


def main():
    ap = argparse.ArgumentParser(description='Datendatei je Karte (data/karte/<name>.js) erzeugen.')
    ap.add_argument('--ziel', default=ROOT, help='Ordner, in den data/karte/ geschrieben wird (Standard: Hauptordner)')
    ap.add_argument('--pruefen', action='store_true', help='nur in einem Zwischenordner erzeugen und prüfen')
    a = ap.parse_args()
    try:
        if a.pruefen:
            with tempfile.TemporaryDirectory() as t:
                n, g = erzeugen(t)
            print(f'Dateien je Karte in Ordnung: {n} Karten, größte {g // 1024} KB.')
        else:
            n, g = erzeugen(a.ziel)
            print(f'{n} Dateien je Karte geschrieben (größte {g // 1024} KB): {os.path.join(a.ziel, "data", "karte")}')
    except daten.DatenFehler as e:
        print(f'::error::{e}' if os.environ.get('GITHUB_ACTIONS') else f'Fehler: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
