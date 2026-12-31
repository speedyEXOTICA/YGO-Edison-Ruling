# YGO Edison Rulings

[Deutsch](#-deutsch) · [English](#-english)

**Alle Individual Card Rulings des Yu-Gi-Oh! Edison-Formats auf einer Seite, auf Deutsch und Englisch.**<br>
**All individual card rulings of the Yu-Gi-Oh! Edison format in one place, in German and English.**

🌐 **Live:** https://rulings.edisonformat.app/

---

## 🇩🇪 Deutsch

### Funktionen

**Suche**
- **Live-Suche** nach deutschem oder englischem Kartennamen, nach früheren Kartennamen, nach **Abkürzungen** aus der Community (z. B. MST, LADD, DAD, JD, REDMD, BTH; Liste in `tools/abkuerzungen.py` und im Regelthema „Kartenkürzel & Sets“) und nach **Passcode** (ab der ersten Ziffer, mit oder ohne führende Null). Ohne Treffer schlägt die Seite bei Tippfehlern ähnliche Namen vor („Meinten Sie: Judgment Dragon“) und zeigt Tipps, etwa „Auch im Ruling-Text suchen“. Ein Klick auf einen Vorschlag oder einen Kartenlink zeigt die Karte auch dann, wenn ein Kartenfilter oder eine Deckliste sie sonst ausblenden würde (der Filter wird dabei zurückgesetzt). Die Taste `/` springt ins Suchfeld, `Esc` leert es.
- **Filter & Ansicht** (Knopf unter dem Suchfeld): nur Karten mit Rulings oder PSCT (voreingestellt), auch im Ruling-Text suchen (Rulings, Kartentexte, Errata, Damage Step, Archiv und die FAQs der Karte, auf Deutsch und Englisch), alle aufklappen, nach FAQ-Thema filtern, nach **Kartenart** (Monster, Zauber, Fallen und ihre Arten wie Synchro oder Schnellzauber), **Attribut**, **Typ** und **Stufe** filtern (die Zahlen in der Auswahl zählen, solange der erste Haken gesetzt ist, nur Karten mit Rulings), Abschnitte untereinander oder nebeneinander (die Seite merkt sich die Anordnung; das Feld ist beim Laden der Seite immer zu).
- **Deckliste prüfen** (Knopf unter „Filter & Ansicht“): Liste einfügen („3 Judgment Dragon“, „Mystical Space Typhoon x2“, Passcodes, Überschriften wie „Side Deck“, „Monster Cards“, „Effect Monsters“ oder „Fusion“ erlaubt), eine `.ydk`-Datei öffnen oder einen `ydke://`-Link einfügen. Die Seite prüft Edison-Bannliste, Anzahl (höchstens 3), Deckgröße (Main 40–60, Extra und Side höchstens 15) und ob Fusions- und Synchromonster im Extra Deck stehen, nennt nicht erkannte Zeilen (mit Vorschlag bei Tippfehlern) und zeigt danach nur die Karten der Liste mit allen Rulings und FAQs. Die Liste bleibt im Browser gespeichert; ✕ zeigt wieder alle Karten.
- **Direktlinks:** `https://rulings.edisonformat.app/#Sangan` öffnet eine Karte, `#faq?i=<FAQ-Nummer>` eine FAQ und `#rules/<Thema>` ein Regelthema (z. B. `#rules/card-abbreviations`). Die Zurück-Taste des Browsers funktioniert dabei wie gewohnt.
- **In eine andere Seite einbetten** (z. B. das Ruling-Fenster einer Duellseite): `https://rulings.edisonformat.app/?q=Sangan` (auch `?card=`) öffnet die Karte gleich aufgeklappt. In einem Rahmen (`<iframe>`) einer anderen Seite zeigt die Seite dann **nur die Rulings dieser Karte**: ohne Titel, Reiter, Suchfeld, „Filter & Ansicht“, Sprachwahl, Hell/Dunkel-Schalter und Fußzeile und ohne Kartentext (Card Text, Edison-Accurate PSCT, Text vor der Errata), den die einbettende Seite selbst zeigt, und ohne die Überschrift „Karten-Rulings“. Alles ist enger gesetzt, Abschnittstitel und Quelle stehen in je einer Zeile. Gibt es den Namen genau, steht nur diese Karte da (nicht „Dark Magician Girl“ bei „Dark Magician“), und zwar ohne Namenszeile mit Schildern und ohne Infozeile (Kartenart, Werte, Set, Passcode), denn die zeigt die einbettende Seite selbst: Das Fenster beginnt mit „Zu:“ und den Sprungknöpfen (.com, .net, ygoretro, FAQ), danach die Rulings. Sprache und Farben gibt die einbettende Seite über die Adresse vor (`lang=`, `theme=`, siehe unten); ohne Angabe zeigt das Fenster beide Sprachen und die Farben des Geräts, nicht eine auf der normalen Seite gemerkte Wahl. Passen mehrere Karten, stehen sie mit Namenszeile untereinander. Die einbettende Seite kann die Karte wechseln, ohne den Rahmen neu zu laden: `rahmen.contentWindow.postMessage({ type: "EDISON_RULING_QUERY", query: "Kartenname" }, "*")`. Links zu Regel- und FAQ-Themen öffnen die ganze Seite in einem neuen Tab, Kartenlinks die andere Karte im Rahmen. Weitere Angaben in der Adresse: `embed=1` (schlanke Ansicht auch ohne Rahmen), `embed=0` (normale Seite auch im Rahmen), `lang=de`, `lang=en` oder `lang=both` (Sprache) und `theme=dark` oder `theme=light` (Farben), z. B. `?q=Sangan&lang=de&theme=dark`, und `close=1`: Dann zeigt das Fenster rechts in der Zeile der Sprungknöpfe ein ×, die Zeile bleibt beim Scrollen oben stehen. Antippen oder Esc schickt der einbettenden Seite `{ type: "EDISON_RULING_CLOSE" }`; schließen muss sie ihr Fenster selbst (gedacht für eine Duellseite, die ihre eigene Kopfzeile mit Name und × weglässt). Sprache und Farben aus der Adresse merkt sich die Seite nicht.

**Karten**
- **Über 3.600 Karten** und 8 Gruppen-Einträge (z. B. Spirit-Monster, Fallenmonster)
- **Infozeile** jeder Karte: Kartentyp (bei Zauber und Fallen die Art, z. B. Schnellzauberkarte), bei Monstern **Attribut, Stufe, Typ, ATK/DEF**, Erscheinungsdatum, **erstes TCG-Set** (Set-Name, Kartennummer, Datum), Passcode, frühere Namen, Abkürzung
- **Schilder** oben an jeder Karte (auch zugeklappt), erst die Eigenschaften, dann die Quellen: Stand auf der **Edison-Bannliste** (Verboten, Limitiert, Semi-limitiert, Nicht erlaubt; die Anzahl steht im Tooltip), **🎯 Zielt / Zielt nicht** (nach edisonrulings.org; bei geöffneter Karte steht dabei, welcher Effekt zielt), dann die Quellen in den Farben ihrer Abschnitte (**edisonformat.com** grün, Errata rot, Archiv grau, **ygoretroformat** lila, **edisonformat.net** gold, **FAQ** blau mit Anzahl). Am Handy sind die Schilder etwas enger gesetzt, damit zugeklappt jede Karte ab 375 px Breite mit höchstens zwei Schilder-Zeilen auskommt
- **Oben in jeder geöffneten Karte:** Sprungknöpfe zu den Abschnitten (edisonformat.com, edisonformat.net, ygoretroformat, FAQ) in den Farben der Schilder, praktisch bei langen Karten am Handy. „ygoretroformat“ springt zum lila Kasten und klappt den Abschnitt darum auf, falls er zu ist. **Ganz unten:** links **Link teilen** (am Handy über das Teilen-Menü, am PC in die Zwischenablage; der Link zeigt in WhatsApp, Discord & Co. eine Vorschau mit dem Kartennamen), rechts **Fehler melden**. Der Browser-Tab zeigt den Namen der geöffneten Karte (in Regeln das Thema).
- **Abschnitte nach Quelle**, farbig markiert und einzeln einklappbar: **Grün** edisonformat.com (Kartentext, Pre-UTW-Rulings mit Quellenverweisen „[REF]“, Errata; „Quelle“ führt auf die Ruling-Seite, auf der die Karte steht, bei zwei Seiten auf beide, bei Errata zusätzlich auf die Errata-Seite), **Gold** edisonformat.net (Edison-PSCT, überarbeitete Post-UTW-Rulings, Damage Step), **Lila** ygoretroformat.com (weitere Rulings), **Grau** Archiv, **Blau** FAQs von edisonrulings.org
- **Damage Step:** für über 350 Karten, in welchem Teilschritt der Effekt aktiviert wird (verpflichtend/optional, Bedingungen)
- **Gedruckter Text vor der Errata** bei über 40 Karten (aufklappbar, nur Englisch)
- **Archiv** (grauer Kasten): einzelne offizielle Rulings aus Konamis alter Card-FAQ (Dez. 2008/Jan. 2009) und frühere Rulings von edisonformat.net (Stand Okt. 2023), die es nur noch auf web.archive.org gibt
- **Kürzel** im PSCT, erklärt unten auf der Seite: Ⓒ Bedingung, Ⓢ Beschwörung (keine Kette), Ⓤ nicht klassifizierter Effekt, Ⓜ Erhaltungskosten, Ⓛ fortdauernder Effekt, ①②③ nummerierte Effekte

**FAQ-Reiter**
- **Über 10.900 FAQs** zu Karten-Interaktionen von edisonrulings.org, vollständig ins Deutsche übersetzt (die genauen Zahlen zeigt die Seite)
- Suche nach Kartenname, **Abkürzung** (z. B. „MST“: alle FAQs mit Mystical Space Typhoon, dazu Fragen, in denen MST steht; die Seite nennt die erkannte Karte), Ruling-Text oder Verweis, Filter „Muss bestimmte Karte(n) enthalten“ (auch mit Abkürzung) und Filter nach Regelthema (Mehrfachauswahl); „geprüft“ markiert FAQs, die auf edisonrulings.org verifiziert sind
- Kartennamen im Text sind Links zur Karte, auf Deutsch und auf Englisch, mit und ohne Anführungszeichen („Sangan wird als Tribut angeboten“), auch Mehrzahl („Dupe Frogs“) und Kürzel („MST“, „LaDD“), ebenso in den Regelthemen.
- **Link kopieren** und **Fehler melden** an jeder FAQ. FAQs, die zu keiner Edison-Karte gehören, findet die Kartensuche unter „Allgemeine FAQ (ohne bestimmte Karte)“.

**Regeln-Reiter**
- 20 Regelthemen: oben unter „Übersicht“ fest die **Originaldokumente**, danach alphabetisch das Edison-Regelwerk (u. a. Priorität, Timing verpassen, Battle Phase & Damage Step, Kartentext lesen (PSCT), Triggereffekte im Edison-Format, Zwillingsmonster), **Time Rule** (Zeitregeln: 45 Minuten, 0-1-2-3-Regel, Entscheidungsduell, Sudden Death, mit Quellen) und **Kartenkürzel & Sets** (alle Abkürzungen mit englischem und deutschem Kartennamen, dazu die legalen Sets mit Code, Name und Erscheinungsdatum, mit Knopf zum eigenen FAQ-Thema „Legale Sets“: 21 FAQs dazu, welche Karten erlaubt sind). Die **Originaldokumente**: Regelbuch 7.0 (Dez. 2008) und 7.1 (Feb. 2010), jeweils auf Englisch und in inoffizieller deutscher Übersetzung, Errata-Liste, Konamis Ruling-Dokumente zu den damaligen Sets, Konamis Gameplay-FAQ und Card-FAQ sowie die Turnierstrafen ab 1. April 2010
- **Suchfeld oben im Regelmenü:** findet Themen über den deutschen oder englischen Titel und über ihren Text (z. B. „Damage Step“ oder „Sangan“). Treffer im Titel stehen oben, danach Themen mit dem Begriff im Text samt Anzahl. Im geöffneten Thema ist der Begriff markiert; `Enter` öffnet den ersten Treffer, `Esc` oder ✕ leert das Feld, die Taste `/` springt bei den Regeln hinein.
- Bei den meisten Themen ein Knopf zu den passenden FAQs

**Seite und App**
- Anzeige **DE**, **EN** oder **DE + EN** nebeneinander (gilt für Inhalte und Bedienung, die Seite merkt sich die Wahl)
- Für **Smartphone, Tablet und PC** optimiert, Dunkelmodus nach Geräteeinstellung oder über den Schalter ☾ / ☀ oben rechts (die Seite merkt sich die Wahl; ist sie gleich der Geräteeinstellung, gilt wieder das Gerät), am Handy ein Knopf „Nach oben“
- Beim ersten Aufruf zeigt eine **Ladeanzeige**, dass die Kartendaten (ca. 2 MB) geladen werden; FAQ und Regeln (ca. 2 MB) kommen danach im Hintergrund
- **Als App installierbar** (Handy und PC) und danach auch ohne Internet nutzbar, samt der Konami-Turnierregeln bei „Time Rule“. Die Regelbuch-PDFs (zusammen fast 8 MB) lädt die Seite erst beim Antippen und merkt sie sich dabei: Ein Regelbuch, das einmal mit Internet geöffnet wurde, öffnet sich danach auch offline; für ein noch nie geöffnetes zeigt die App ohne Internet einen kurzen Hinweis. Geteilte Kartenlinks (`/k/<kartenname>/`) öffnen in der App auch ohne Internet die Karte. Eine neue Fassung lädt die Seite beim nächsten Öffnen im Hintergrund und zeigt dann „Neue Version geladen“ mit einem Knopf zum Neuladen. Unten auf der Seite steht der **Stand**.
- **Link-Vorschau** mit Bild beim Teilen in WhatsApp, Discord & Co., für jede Karte mit eigenem Titel und eigener Beschreibung (Knopf „Link teilen“, Adresse `https://rulings.edisonformat.app/k/<kartenname>/`, leitet sofort zur Karte weiter)
- **Ohne Internet als Datei:** Repository herunterladen (**Code** → **Download ZIP**), entpacken und `index.html` per Doppelklick öffnen. Dann gibt es keinen App-Speicher, und „Link kopieren“ kopiert den Link auf edisonrulings.org. Findet die Seite ihre Datendateien nicht (z. B. wenn `index.html` allein geöffnet wird), zeigt sie ein Fenster, in dem man die Dateien aus `data/js/` auswählen kann.
- **Fehler melden** an jeder Karte und jeder FAQ. Ganz unten auf der Seite (unter Quellen und Stand) steht der Block **Mitmachen auf GitHub · Contribute on GitHub**. Er ist beim Öffnen zugeklappt, ein Tipp auf die Überschrift klappt ihn auf, mit **Fehler melden**, **Sicherheitslücke melden (nicht öffentlich)**, **Diskussionen** (Fragen und Ideen) und **Änderungsvorschläge** (Pull Requests). Die Beschriftung folgt der Sprachauswahl.
- **Wöchentliche Prüfung der Quellen** auf GitHub: jeden Montag um 00:01 Uhr; Änderungen landen als Textdateien in `data/update/` (siehe unten)
- **Monatliche Linkprüfung** auf GitHub: am 1. jedes Monats; tote Links stehen dann im Issue „Tote Links gefunden“ (siehe **Entwicklung**)

### Fehler melden und mitmachen
- **Fehler gefunden?** Auf der Seite die Karte öffnen und ganz unten auf **Fehler melden** tippen. Auf GitHub öffnet sich eine Meldung, in der Karte und Link schon stehen; du schreibst nur noch, was falsch ist und was richtig wäre, am besten mit Quelle. Bei FAQs steht der Knopf neben „Link kopieren“, für alles andere gibt es ihn unten auf der Seite im Block **Mitmachen auf GitHub**. Direkt auf GitHub: **Issues** → **New issue** → **Fehler melden · Report an error**. Dafür braucht man ein kostenloses GitHub-Konto.
- **Frage oder Idee?** Unten auf der Seite **Mitmachen auf GitHub** aufklappen und auf **Diskussionen** tippen. Dort kann man Fragen zu Rulings stellen, Ideen für die Seite vorschlagen und sich austauschen.
- **Sicherheitslücke gefunden?** Bitte nicht als Meldung (Issues sind öffentlich), sondern unten auf der Seite **Mitmachen auf GitHub** aufklappen und auf **Sicherheitslücke melden (nicht öffentlich)** tippen. Auf GitHub öffnet sich ein vertrauliches Formular, das nur du und der Betreiber sehen. Was als Sicherheitslücke zählt, steht in [`.github/SECURITY.md`](.github/SECURITY.md).
- **Selbst ändern:** Wer sich mit GitHub auskennt, kann die Dateien in `data/js/` bearbeiten und einen **Pull Request** stellen (Reiter **Pull requests** im Repository oder unten auf der Seite **Änderungsvorschläge**). Englische Texte stehen in `cards-en.js` und `faq-en.js`, deutsche in `cards-de.js` und `faq-de.js` (Felder siehe **Datenfelder**). Jeder Pull Request wird auf GitHub automatisch getestet (siehe **Entwicklung**).

### Quellen
| Quelle | Inhalt |
|---|---|
| [edisonformat.com](https://www.edisonformat.com) | Kartentext, historische Rulings (Pre-UTW) und Errata |
| [edisonformat.net](https://edisonformat.net) | Überarbeitete Rulings (Post-UTW), Edison-PSCT, Bannliste (März 2010), Regeln, Damage-Step-Teilschritte, Originaldokumente |
| [edisonrulings.org](https://edisonrulings.org) | FAQ / Karten-Interaktionen, Regelthemen und „zielt / zielt nicht“ je Karte |
| [ygoretroformat](https://ygoretroformat.com) | Zusätzliche Rulings (ohne Quellenangabe; bei Widerspruch gilt edisonformat.net) |
| [web.archive.org](https://web.archive.org) | Archiv: einzelne Rulings aus Konamis alter Card-FAQ (2008/09) und frühere Rulings von edisonformat.net, Gameplay-FAQ und Turnierstrafen von Konami |
| [edisonformat.com/legal-sets](https://www.edisonformat.com/legal-sets.html) | Legale Sets (im Regelthema „Kartenkürzel & Sets“) |
| [YGOPRODeck](https://ygoprodeck.com/) | Erstes TCG-Set, Attribut, Stufe, Typ, ATK/DEF je Karte |
| [YGO_ProxyForge](https://github.com/GregorioCavulla/YGO_ProxyForge) | Gedruckter Text vor der Errata (MIT-Lizenz) |
| [Konami Europe, Turnierregeln 02/2010](data/pdf/KDE_YuGiOh_Policy1-0_EN.pdf) | Grundlage von „Time Rule“; englisches Original und deutsche Übersetzung liegen in `data/pdf/` |
| Konami, Regelbuch [7.0 (12/2008)](data/pdf/RULEBOOK7-0_EN.pdf) und [7.1 (02/2010)](data/pdf/RULEBOOK7-1_EN.pdf) | Verlinkt bei „Originaldokumente“, 7.0 auch bei „Time Rule“; inoffizielle deutsche Übersetzungen: [7.0](data/pdf/RULEBOOK7-0_DE.pdf), [7.1](data/pdf/RULEBOOK7-1_DE.pdf) |

Rulings, PSCT und FAQs sind im Original englisch; die deutsche Fassung ist von Übersetzern und KI übersetzt. Deutsche Kartennamen und Kartentexte stammen aus der deutschen Kartenliste.

### Als App installieren

- **Android (Chrome):** Menü ⋮ → „App installieren“ bzw. „Zum Startbildschirm hinzufügen“
- **iPhone/iPad (Safari):** Teilen → „Zum Home-Bildschirm“
- **PC (Chrome/Edge):** Installieren-Symbol rechts in der Adresszeile

### 📁 Ordnerstruktur

```
index.html                  Die Seite (HTML + JavaScript)
README.md                   Diese Beschreibung
LICENSE                     MIT-Lizenz für den Code (siehe Hinweis und Lizenz)
404.html                    Falsche Adresse → nach 10 s zur Startseite
sw.js                       Offline-Speicher der App
.gitignore                  Systemdateien und versteckte Dateien nicht hochladen
.gitattributes              Sprachstatistik ohne sw.js und Punkt-Dateien; PDFs binär
.prettierrc.json            Einstellungen für Prettier (Code-Format)
data/
  css/
    style.css               Gestaltung der Seite
    manifest.webmanifest    App-Name, Symbole, Farben
  js/
    cards-en.js             Kartendaten Englisch + alle Angaben ohne Sprache
    cards-de.js             Kartendaten Deutsch
    faq-en.js               FAQ und Regeln Englisch
    faq-de.js               FAQ und Regeln Deutsch
  img/
    favicon.svg             Symbol im Browser-Tab
    favicon-32.png          Symbol im Browser-Tab (PNG)
    apple-touch-icon.png    Symbol am iPhone-Startbildschirm
    icon-192.png            App-Symbol
    icon-512.png            App-Symbol
    icon-maskable-512.png   App-Symbol Android (randlos)
    preview-klein.png       Vorschaubild beim Teilen (256×256, kleine Vorschau)
    preview.png             Großes Vorschaubild (1200×630), für GitHub „Social preview“
  pdf/                      Konami-Dokumente, verlinkt bei „Time Rule“ und „Originaldokumente“
    KDE_YuGiOh_Policy1-0_EN.pdf  Turnierregeln 02/2010, Original (Englisch)
    KDE_YuGiOh_Policy1-0_DE.pdf  Deutsche Übersetzung
    RULEBOOK7-0_EN.pdf      Regelbuch 7.0 (12/2008), Original (Englisch)
    RULEBOOK7-0_DE.pdf      Inoffizielle deutsche Übersetzung
    RULEBOOK7-1_EN.pdf      Regelbuch 7.1 (02/2010), Original (Englisch)
    RULEBOOK7-1_DE.pdf      Inoffizielle deutsche Übersetzung
  update/                   Wöchentliche Prüfung (nicht für die Seite)
    pruefung.py             Prüfskript, läuft auf GitHub
    rulings.txt             Geänderte Rulings, Errata, Bannliste
    text.txt                Geänderte Effekttexte (Kartentext, PSCT)
    faq.txt                 Geänderte FAQs und Regelthemen
    protokoll.txt           Eine Zeile je Prüfung (automatisch)
tools/                      Werkzeuge für die Daten (nicht für die Seite)
  daten.py                  Datendateien lesen, prüfen, schreiben
  seite_aktualisieren.py    VERSION in sw.js und Stand setzen
  legale_sets.py            Legale Sets (Abschnitt in „Kartenkürzel & Sets“) erzeugen
  erstes_set.py             Erstes TCG-Set je Karte eintragen
  text_vor_errata.py        Gedruckten Text vor der Errata eintragen
  abkuerzungen.py           Abkürzungen (MST, LADD …) und Regelthema „Kartenkürzel & Sets“
  kartenwerte.py            Attribut, Typ, Stufe, ATK/DEF eintragen
  zielt.py                  „zielt / zielt nicht“ eintragen
  vorschau_seiten.py        Vorschauseiten je Karte (k/) erzeugen, nur beim Veröffentlichen
  karten_einzeln.py         Datendatei je Karte (data/karte/) für das eingebettete Fenster, nur beim Veröffentlichen
  texte_pruefen.py          Wiederkehrende Schreibfehler suchen
  links_pruefen.py          Tote Links suchen
tests/
  seite.test.mjs            Kurztest der Seite in Chrome
.github/                    Versteckter Ordner für GitHub
  SECURITY.md               Sicherheitslücken privat melden
  dependabot.yml            Monatlich neuere Fassungen der Actions vorschlagen
  workflows/
    rulings-pruefung.yml    Rulings prüfen: montags 00:01 Uhr
    links-pruefen.yml       Links prüfen: am 1. jedes Monats
    seite-aktualisieren.yml Nach jedem Hochladen: neue Fassung setzen
    seite-testen.yml        Kurztest bei Pull Requests und Uploads
    seite-veroeffentlichen.yml Nach bestandener Prüfung: Seite online stellen
  ISSUE_TEMPLATE/
    fehler-melden.yml       Formular „Fehler melden“
    config.yml              Auswahl bei „New issue“ mit Discussions
```

`rulings.txt`, `text.txt` und `faq.txt` gibt es nur, wenn sich etwas geändert hat. Den Ordner `k/` (Vorschauseiten je Karte) gibt es nur auf der veröffentlichten Seite: Die Action **Seite veröffentlichen** erzeugt ihn jedes Mal neu, im Repository steht er nicht (`.gitignore`). Der gespeicherte Stand der Quellen liegt nicht in diesem Ordner, sondern im eigenen Branch `rulings-stand` (bitte nicht löschen).

Die Seite braucht nur `index.html`, `sw.js`, `404.html` und den Ordner `data/` mit `css/`, `js/` und `img/` (dazu `pdf/` für die PDFs bei „Time Rule“ und „Originaldokumente“), alles genau so wie oben. Nur diese Dateien stellt die Action **Seite veröffentlichen** online. `sw.js` muss neben `index.html` liegen, sonst funktioniert der Offline-Speicher nicht. Eine neue PDF in `data/pdf/` gehört in `sw.js` in die Liste `FILES` (immer offline) oder `REGELBUECHER` (offline nach dem ersten Öffnen); der Kurztest meldet eine fehlende. `data/update/`, `tools/`, `tests/` und `.github/` sind für die wöchentliche Prüfung, die Meldevorlage und die Pflege (siehe **Entwicklung**).

### Wöchentliche Prüfung

Jeden Montag um 00:01 Uhr (deutsche Zeit) vergleicht die GitHub Action **Rulings prüfen** (`.github/workflows/rulings-pruefung.yml`, Skript `data/update/pruefung.py`) die Quellen mit dem zuletzt gespeicherten Stand: edisonformat.com (Rulings-Seiten und Errata), edisonformat.net (Karten, PSCT, Rulings, Damage Step, Bannliste), edisonrulings.org (FAQs, Regelthemen, Themen) und ygoretroformat.com. Sie übersetzt nichts und ändert nichts an `data/js/`. Hat sich etwas geändert, legt sie in `data/update/` bis zu drei Textdateien ab und eröffnet auf GitHub ein Issue „Ruling-Änderungen vom …“, über das du benachrichtigt wirst:

| Datei | Inhalt |
|---|---|
| `rulings.txt` | Card Rulings von edisonformat.com und edisonformat.net, Errata, ygoretroformat, Damage Step, Bannliste |
| `text.txt` | Kartentext (edisonformat.com) und Edison-PSCT (edisonformat.net), neue oder entfernte Karten |
| `faq.txt` | FAQs und Regelthemen von edisonrulings.org |

Eine Datei wird nur ersetzt, wenn es in ihrem Bereich neue Änderungen gibt; die anderen bleiben mit ihren noch offenen Einträgen liegen. Die Links im Issue zeigen genau den Stand dieser Prüfung, so findest du auch eine inzwischen ersetzte Fassung wieder. Nur wenn die Textdateien nicht gespeichert werden konnten, führen sie nicht dorthin; das steht dann unter **Achtung** im Issue. So liest du einen Eintrag:
- Er nennt die Datei in `data/js/`, die Karte (`"name"`) bzw. die FAQ (`"i"`), das Feld und die Zeile.
- **ENGLISCH** zeigt ALT und NEU aus der Quelle. **DEUTSCH** zeigt den jetzigen Text; an der neuen Stelle steht `»HIER DEUTSCH EINTRAGEN«` für deine Übersetzung.
- ALT und NEU stehen so da wie in der Datei: `\"` ist ein Anführungszeichen, `\n` ein Zeilenumbruch. Deutsche „ “ kannst du direkt schreiben, gerade Anführungszeichen als `\"`.
- Am besten von unten nach oben abarbeiten, dann stimmen die Zeilennummern weiter oben noch.

Verglichen wird immer Quelle mit Quelle. Deine eigenen Korrekturen und von Hand eingetragene Texte tauchen deshalb nicht jede Woche wieder auf. Ist eine Quelle nicht erreichbar oder lässt sich eine Datei in `data/js/` nicht lesen (zum Beispiel ein vergessenes `\"`), zeigt der Lauf ein rotes X, GitHub schickt dir eine E-Mail, und im Issue steht, was los ist. Lädst du genau während der Prüfung etwas hoch, holt sie deinen Upload nach und speichert danach; klappt das nicht, gibt es ebenfalls ein rotes X und dieselben Änderungen kommen nächste Woche wieder. Ist eine Karte bei edisonformat.net einmal nicht abrufbar, merkt sich die Prüfung ihren alten Text und vergleicht beim nächsten Mal weiter.

Nicht wöchentlich geprüft werden das Archiv, die Legalen Sets, das erste TCG-Set, der Text vor der Errata und die eigenen Regelthemen „Originaldokumente“, „Time Rule“ und „Kartenkürzel & Sets“ sowie die „Separaten Regeln“ bei den Karten (Feld `cp`). Legale Sets, erstes Set und Text vor der Errata frischen bei Bedarf die Werkzeuge in `tools/` auf (siehe **Entwicklung**).

Die Prüfung läuft seit dem 22.12.2026. Ihren Stand legt sie im Branch `rulings-stand` ab (oben links bei **main** ▾ zu sehen); er gehört nicht zur Seite, und ein Upload in den Hauptzweig kann ihn nicht löschen. Nach jedem Lauf schreibt sie eine Zeile in `data/update/protokoll.txt`; dadurch bleibt der Zeitplan aktiv (GitHub schaltet ihn sonst nach 60 Tagen ohne Änderung im Repository ab). Von Hand starten: **Actions** → **Rulings prüfen** → **Run workflow**. Den Zeitplan ändert man in `.github/workflows/rulings-pruefung.yml`; eine Kopie davon gibt es nicht mehr.

### Fehlermeldungen und Sicherheitslücken über GitHub

Alle Knöpfe führen zum Repository [speedyexotica/YGO-Edison-Ruling](https://github.com/speedyexotica/YGO-Edison-Ruling); die Adresse steht in `index.html` (Suche nach `YGO-Edison-Ruling`).
- **Fehler melden** (an jeder Karte, an jeder FAQ und unten auf der Seite) öffnet ein neues Issue mit dem Formular `.github/ISSUE_TEMPLATE/fehler-melden.yml`. Titel, Karte bzw. FAQ und Link zur Stelle sind schon eingetragen; das Formular fragt außerdem, was falsch ist (Ruling, Übersetzung, Kartentext, Kartenname, Errata, Bannliste, FAQ, Regeln, Seite, Sonstiges), nach einer Beschreibung, nach der Quelle und bei Problemen mit der Seite nach Gerät und Browser. Meldungen bekommen das Label `bug`. Ist eine Meldung erledigt, die Stelle in `data/js/` korrigieren und das Issue mit **Close issue** schließen.
- **Diskussionen** sind für Fragen und Ideen; darauf verweisen das Formular und die Auswahl bei **New issue** (`.github/ISSUE_TEMPLATE/config.yml`).
- **Sicherheitslücke melden (nicht öffentlich)** öffnet das vertrauliche Meldeformular von GitHub ([`security/advisories/new`](https://github.com/speedyexotica/YGO-Edison-Ruling/security/advisories/new)). Die Meldung sehen nur der Melder und der Betreiber. Die Regeln dazu stehen in [`.github/SECURITY.md`](.github/SECURITY.md); GitHub zeigt sie im Reiter **Security** und bei **New issue** an. Neue Meldungen kündigt GitHub per E-Mail an; sie stehen unter **Security** → **Advisories**.
- **Änderungsvorschläge** öffnet die Liste der Pull Requests.
- Die Beschriftung folgt der Sprachauswahl: DE „Fehler melden“, „Sicherheitslücke melden (nicht öffentlich)“, „Diskussionen“, „Änderungsvorschläge“; EN „Report an error“, „Report a Vulnerability (private)“, „Discussions“, „Pull Requests“; DE+EN beides mit „ - “.
- Formular und Auswahl liegen nur in `.github/ISSUE_TEMPLATE/`, denn GitHub liest sie nur dort. Am Mac ist der Ordner `.github` versteckt: Im Finder blendet ⌘⇧. (Befehl + Umschalt + Punkt) ihn ein, auf GitHub ist er normal zu sehen.

### Einstellungen auf GitHub

Diese Einstellungen braucht die Seite; alle sind eingeschaltet (Stand 23.12.2026). Nur bei einem neuen Repository muss man sie wieder setzen.

| Einstellung | Wo | Wofür |
|---|---|---|
| **Workflow permissions: Read repository contents and packages permissions** (nur lesen) | Settings → Actions → General | Sichere Grundeinstellung für alle Actions. Rulings prüfen, Seite aktualisieren und Seite veröffentlichen holen sich ihre Schreibrechte selbst (`permissions:` in ihrer Workflow-Datei); eine neue Action ohne `permissions:` kann so nichts im Repository ändern |
| **Issues** | Settings → General → Features | Fehler melden, Hinweise der Wochenprüfung |
| **Discussions** | Settings → General → Features | Knopf „Diskussionen“ |
| **Private vulnerability reporting** | Settings → Advanced Security ([direkt](https://github.com/speedyexotica/YGO-Edison-Ruling/settings/security_analysis)) | Knopf „Sicherheitslücke melden“; ohne sie landet man auf einer Fehlerseite |
| **GitHub Pages:** Source **GitHub Actions**, Custom domain `rulings.edisonformat.app` | Settings → Pages | Seite unter rulings.edisonformat.app, veröffentlicht nur nach bestandener Prüfung (Action Seite veröffentlichen). Die Domain gilt allein aus dieser Einstellung, eine Datei `CNAME` braucht es dafür nicht |
| **Allow squash merging** (Merge-Commits aus) | Settings → General → Pull Requests | Ein Pull Request wird ein Commit |
| **About:** Beschreibung, Website `https://rulings.edisonformat.app/`, Topics | Zahnrad neben „About“ auf der Startseite des Repositorys | Kurzbeschreibung und Link zur Seite oben rechts im Repository |
| **Social preview:** `data/img/preview.png` hochladen | Settings → General → Social preview → Edit → Upload an image | Vorschaubild, wenn jemand den Link zum Repository teilt (sonst ein Bild von GitHub) |

### 🛠️ Entwicklung

- **Das Repository ist die einzige Quelle der Seite.** Die Action **Seite veröffentlichen** stellt den Hauptzweig `main` online, sobald er die Prüfung bestanden hat. Änderungen werden direkt hier gemacht: im Browser auf GitHub (Stift-Symbol), per Pull Request oder mit Git. Ein älteres ZIP oder einen alten Klon bitte nicht über die Dateien hochladen, sonst gehen neuere Änderungen verloren; vorher immer den neuesten Stand holen (`git pull`). `.gitignore` hält bei Git und GitHub Desktop Systemdateien (`.DS_Store`, `Thumbs.db`, `desktop.ini`), `__pycache__/`, `node_modules/` und alle versteckten Dateien (Name beginnt mit einem Punkt) heraus, außer `.gitignore`, `.gitattributes`, `.github/` und `.prettierrc.json`. Eine neue versteckte Datei, die ins Repository soll, dort mit `!` eintragen. Beim Hochladen im Browser gilt `.gitignore` nicht: am Mac deshalb nicht den ganzen Ordner hineinziehen, sonst kommt eine `.DS_Store` mit, sondern die Dateien im Ordner markieren und hineinziehen.
- **Neue Fassung für alle Besucher (automatisch):** Nach jedem Hochladen von `index.html`, `sw.js` oder Dateien in `data/css/`, `data/js/`, `data/img/`, `data/pdf/` oder `tools/` in den Hauptzweig startet die Action **Seite aktualisieren** (`.github/workflows/seite-aktualisieren.yml`). Sie prüft die Datendateien (lesbar, Deutsch und Englisch mit denselben Karten in derselben Reihenfolge, Pflichtfelder jeder FAQ und jedes Regelthemas), berechnet `VERSION` in `sw.js` aus dem Inhalt aller Dateien, die die App offline speichert, und setzt den **Stand** (unten auf der Seite) auf das heutige Datum. Hat sich etwas geändert, speichert sie einen kleinen Commit „Neue Fassung für Besucher (sw.js, Stand)“. Browser und installierte App holen die neue Fassung dann beim nächsten Öffnen von selbst. `VERSION` und Stand nie von Hand ändern. Ist eine Datendatei kaputt (z. B. ein fehlendes Komma), wird der Lauf rot und nennt Datei und Zeile; veröffentlicht wird dann nichts (nächster Punkt).
- **Veröffentlichen nur nach bestandener Prüfung (automatisch):** Die Action **Seite veröffentlichen** (`.github/workflows/seite-veroeffentlichen.yml`) stellt die Seite online. Sie läuft nach jedem Hochladen in den Hauptzweig, nach jedem erfolgreichen Lauf von **Seite aktualisieren** und nach jedem Lauf von **Rulings prüfen** (deren eigene Commits starten sonst keine Action), außerdem von Hand über **Actions** → **Seite veröffentlichen** → **Run workflow**. Jeder Lauf nimmt den neuesten Stand von `main`, prüft die Datendateien wie oben und prüft, dass `VERSION` in `sw.js` zum Inhalt passt. Nur dann erzeugt er die Vorschauseiten je Karte (`k/<kartenname>/`, `tools/vorschau_seiten.py`; geht das schief, wird ohne sie veröffentlicht, mit einer Warnung) und veröffentlicht nur die Dateien der Seite: `index.html`, `sw.js`, `404.html`, `data/css/`, `data/js/`, `data/img/`, `data/pdf/` und die Vorschauseiten. README, LICENSE, `tools/`, `tests/`, `data/update/` und die Punkt-Dateien bleiben nur auf GitHub. Braucht die Seite einmal einen neuen Ordner, gehört er in die Liste im Schritt „Dateien der Seite zusammenstellen“; fehlt im Paket eine Datei, die `sw.js` offline speichert, wird der Lauf rot und veröffentlicht nichts. Ist eine Datendatei kaputt, wird der Lauf rot und nennt Datei und Zeile, und alle Besucher sehen weiter die letzte geprüfte Fassung, auch wer die Seite zum ersten Mal öffnet. Passt `VERSION` noch nicht, weil **Seite aktualisieren** sie gerade setzt, endet der Lauf grün mit einem Hinweis, und veröffentlicht wird gleich danach. Läuft **Seite aktualisieren** dabei nicht (z. B. weil ihr letzter Lauf rot war), wird der Lauf rot und bittet, **Seite aktualisieren** über **Run workflow** neu zu starten, damit keine alte Fassung unbemerkt online bleibt. Fehlt eine Datei, die in `sw.js` unter `FILES` steht, wird er ebenfalls rot. Voraussetzung ist unter **Settings → Pages** bei **Source** die Einstellung **GitHub Actions**. Steht dort **Deploy from a branch**, veröffentlicht GitHub den Hauptzweig ungeprüft selbst, und die Action meldet das nur als Warnung.
- **Kurztest (automatisch):** Die Action **Seite testen** (`.github/workflows/seite-testen.yml`) läuft bei jedem Pull Request und nach jedem Hochladen von `index.html`, `sw.js`, `README.md` oder Dateien in `data/`, `tools/`, `tests/` oder `.github/workflows/`. Sie prüft die Datendateien, erzeugt probeweise die Vorschauseiten je Karte (alle Ordnernamen verschieden) und öffnet die Seite in Chrome: Kartenliste, Suche (auch mit deutschem Namen), Kartendetails mit erstem TCG-Set und Text vor der Errata, FAQ, Regeln, Legale Sets (alter Link führt zu „Kartenkürzel & Sets“), das Regelthema Time Rule (alle drei Sprachen, Menü von A bis Z, Quellen und eigene PDFs, Tabellen am Handy), die Regelbuch-Links bei Originaldokumente, ob jeder Link auf eine eigene PDF zu einer vorhandenen Datei in `data/pdf/` führt und jede PDF dort in `sw.js` eingetragen ist, Sprachwahl, den GitHub-Block unten auf der Seite (zugeklappt, Reihenfolge, Ziele, Beschriftung), Direktlinks, Tastatur-Fokus (auch rückwärts unter dem festen Kopf), Ansagen für Bildschirmleser, Regel-Menü am Handy, Kartenlinks trotz FAQ-Thema-Filter, Quell-Links älterer Regelthemen, die Links zwischen den Regelthemen Priorität und Priorität für Aktivierungseffekte, Quellenverweise („[REF]“, „HERE“) als Links, Quell-Links der Karten (auch zwei Seiten und Errata), keine doppelten Leerzeichen in PSCT und .net-Rulings und der Regelthemen von edisonrulings.org, Direktlink zur Allgemeinen FAQ (auch solange die FAQ noch lädt, mit Ruling-Text-Suche), Regelbücher ohne Internet (nach dem ersten Öffnen gespeichert, sonst der Hinweis „Nur mit Internet“, vertippte Adressen führen zur Startseite, keine Skriptfehler mit Service Worker), „Erneut versuchen“ bei Verbindungsabbruch, das Notfall-Ladefenster (liest gewählte Dateien nur als Daten und führt nie Code aus), Abkürzungen und „Meinten Sie“ in der Suche, Abkürzungen in der FAQ-Suche und im FAQ-Kartenfilter (alle drei Sprachen, „TT“ nicht in „Battle“), das Regelthema Kartenkürzel & Sets, Kartenlinks und „Meinten Sie“ trotz Kartenfilter oder Deckliste, Kartenlinks in den englischen FAQ- und Regeltexten (auch Mehrzahl und Kürzel, nicht auf die Karte selbst), Kartenlinks in den deutschen FAQ-Texten (Namen ohne Anführungszeichen, mit Apostroph oder &, keine klein geschriebenen Wörter), Kartenwerte in der Infozeile, die Schilder oben (zielt, Bannliste, edisonformat.com), Link teilen, Sprungknöpfe (auch zum lila ygoretroformat-Kasten) und Tab-Titel, Kartenfilter (englisch bei DE+EN, Zahlen), Deckliste prüfen (Text, Passcodes, `ydke://`, Bannliste, Deckgröße, Überschriften, Raimei/Rai-Mei), die Einbett-Ansicht (`?q=` in einem fremden Rahmen nur mit den Rulings der Karte ohne Namens- und Infozeile und ohne Kartentext, Sprachwahl und Hell/Dunkel, Kartenwechsel per Nachricht, Regel- und FAQ-Links in neuem Tab, `embed=0`/`embed=1`, `lang=`, `theme=`, ohne die gemerkte Wahl, × mit `close=1`, Nachricht vor dem Laden der Daten) sowie den Hell/Dunkel-Schalter und die Tasten `/` und `Esc`. Keine Skriptfehler erlaubt. Im selben Lauf sucht der Job **Texte prüfen** (`tools/texte_pruefen.py`) in den deutschen Texten nach doppelten Leerzeichen, Leerzeichen vor Komma, geraden Anführungszeichen, englischen Kartennamen in „…“ und nach `http://`-Links. Er ist nur ein Hinweis (Funde als Warnung im Lauf) und hält nichts auf.
- **Links prüfen (automatisch, monatlich):** Die Action **Links prüfen** (`.github/workflows/links-pruefen.yml`, Skript `tools/links_pruefen.py`) prüft am 1. jedes Monats um 04:00 Uhr alle Links der Seite und der Daten (höchstens ein Abruf je Sekunde und Seite). Tote Links (404, 410, Adresse unbekannt) schreibt sie in das Issue **Tote Links gefunden** (legt es an oder aktualisiert es) und schließt es, sobald alle wieder gehen. Seiten, die Skripte sperren (z. B. Pojo, Yugipedia, Fandom), stehen dort nur eingeklappt als „unklar“. Gewollt tote Links (z. B. das abgeschaltete Forum duelistgroundz.com als Beleg) stehen in `BEKANNT_TOT` im Skript. Von Hand: **Actions** → **Links prüfen** → **Run workflow**.
- **Dependabot** (`.github/dependabot.yml`): schaut einmal im Monat, ob es neuere Fassungen der Actions gibt (checkout, setup-node, upload-pages-artifact, deploy-pages), und öffnet dann einen gebündelten Pull Request mit neuer SHA und neuem Versionskommentar. Nichts wird von selbst übernommen.
- **Datenformat:** Jede Datei in `data/js/` besteht aus einem Kommentar oben und Zeilen `window.NAME=<JSON>;` (`EDCARDS` in `cards-en.js`, `EDCARDS_DE` in `cards-de.js`, `EDFAQ` und `EDRULES` in `faq-en.js`, `EDFAQ_DE` und `EDRULES_DE` in `faq-de.js`). Nur JSON, kein JavaScript-Code: Das Notfall-Ladefenster liest die Dateien als JSON. `cards-en.js` und `cards-de.js` haben dieselben Karten in derselben Reihenfolge; deutsche FAQs und Regelthemen gehören über `i` bzw. `id` zu den englischen. Die Felder stehen unter **Datenfelder** und im Kommentar oben in jeder Datei.
- **Werkzeuge** (Python 3.11 oder neuer, sonst nichts zu installieren), im Hauptordner aufrufen:
  - `python3 -I tools/daten.py`: Datendateien nur prüfen (auch: im Dateikopf nur Kommentare, in den Texten nur einfaches HTML ohne Ereignisse wie `onclick=`, ohne `<script>`/`<img>` und ohne `javascript:`-Links; die erlaubten Tags stehen in `HTML_TAGS`)
  - `python3 -I tools/seite_aktualisieren.py`: dasselbe wie die Action (mit `--pruefen` nur prüfen, ob `VERSION` passt: Exit 2 = passt nicht, Exit 1 = Fehler)
  - `python3 -I tools/legale_sets.py`: Abschnitt „Legale Sets“ im Regelthema „Kartenkürzel & Sets“ neu von edisonformat.com holen (`--datei X.html` nimmt eine gespeicherte Seite; den Abschnitt „Kartenkürzel“ übernimmt es unverändert)
  - `python3 -I tools/erstes_set.py`: erstes TCG-Set je Karte neu von YGOPRODeck holen (`--quelle ORDNER` nimmt gespeicherte Daten)
  - `python3 -I tools/text_vor_errata.py`: gedruckten Text vor der Errata neu von YGO_ProxyForge holen (`--datei X.json` nimmt eine gespeicherte Datei)
  - `python3 -I tools/abkuerzungen.py`: Abkürzungen aus der Liste im Skript in die Kartendaten schreiben und den Abschnitt „Kartenkürzel“ im Regelthema „Kartenkürzel & Sets“ (Tabelle DE + EN) und das FAQ-Thema „Legale Sets“ (Liste `FAQ_SETS`) neu bauen (neue Abkürzung: dort eintragen und das Skript laufen lassen)
  - `python3 -I tools/kartenwerte.py`: Attribut, Typ, Stufe, ATK/DEF neu von YGOPRODeck holen (`--quelle ORDNER` nimmt eine gespeicherte `cardinfo.json`)
  - `python3 -I tools/zielt.py`: „zielt / zielt nicht“ neu von edisonrulings.org holen (`--quelle DATEI` nimmt eine gespeicherte `cards.json`; meldet Hinweise ohne deutsche Fassung)
  - `python3 -I tools/vorschau_seiten.py`: Vorschauseiten je Karte nach `k/` schreiben (`--pruefen` nur probeweise; macht sonst die Action)
  - `python3 -I tools/karten_einzeln.py`: Datendatei je Karte nach `data/karte/` schreiben, damit das eingebettete Fenster nur eine Karte lädt (`--pruefen` nur probeweise; macht sonst die Action)
  - `python3 -I tools/texte_pruefen.py`: deutsche Texte auf wiederkehrende Schreibfehler prüfen (gewollte Stellen in `ERLAUBT` im Skript)
  - `python3 -I tools/links_pruefen.py`: alle Links prüfen (dauert etwa 10 Minuten; `--nur HOST` nur eine Seite)
  - **Windows:** statt `python3` den Befehl `py` nehmen (z. B. `py -I tools/daten.py`). `seite_aktualisieren.py` braucht dort einmal `py -m pip install tzdata`, weil Windows keine Zeitzonendaten mitbringt (sonst Fehler `ZoneInfoNotFoundError`). Nach einem Git-Klon mit Windows-Zeilenenden (CRLF) meldet `--pruefen` eine andere `VERSION`; das ist harmlos, die Action rechnet auf GitHub selbst.
  - **Mac:** Das mitgelieferte `python3` ist meist älter als 3.11 (`python3 --version` zeigt es). Neueres Python gibt es auf python.org oder mit Homebrew (`brew install python`). Beim Python von python.org einmal **Install Certificates.command** im Ordner Programme → Python 3.x doppelklicken, sonst brechen `legale_sets.py`, `erstes_set.py`, `text_vor_errata.py`, `kartenwerte.py`, `zielt.py` und `links_pruefen.py` mit `CERTIFICATE_VERIFY_FAILED` ab.
- **Tests am eigenen Rechner** (Node.js 22 und Google Chrome): `npm install --no-save --prefix tests playwright-core@1.66.1`, danach `node --test tests/seite.test.mjs`. Für einen anderen Chrome oder Chromium: `CHROME_PATH=/pfad/zu/chrome node --test tests/seite.test.mjs`.
- **Code-Format:** `index.html`, `sw.js`, `data/css/style.css` und `tests/seite.test.mjs` sind mit Prettier formatiert (Einstellungen in `.prettierrc.json`): `npx prettier@3.10.3 --write index.html sw.js data/css/style.css tests/seite.test.mjs`. Die Dateien in `data/js/` nicht mit Prettier formatieren.

### Datenfelder

Jede Karte in `cards-en.js` hat `name` (englischer Name), `passcode` und `page`; in `cards-de.js` `name` (englischer Name zur Kontrolle) und `page`. Es stehen nur Felder da, die die Karte auch hat.

| `page` in `cards-en.js` | Inhalt | `page` in `cards-de.js` |
|---|---|---|
| `en` | Name | `de` |
| `t`, `d` | Kartentyp, Erscheinungsdatum JJJJ-MM-TT | |
| `b` | Bannliste: 0 Verboten, 1 Limitiert, 2 Semi-limitiert, 3 Nicht erlaubt | |
| `fs` | Erstes TCG-Set `[Kartennummer, Set, JJJJ-MM-TT]` | |
| `ab` | Abkürzungen für die Suche, z. B. `["MST"]` (`tools/abkuerzungen.py`) | |
| `at`, `ra`, `lv`, `ak`, `df` | Attribut (`LIGHT` …), Typ (`Dragon` …; bei Zauber und Fallen die Art: `Quick-Play`, `Continuous` …), Stufe, ATK, DEF (`-1` = „?“) (`tools/kartenwerte.py`) | |
| `tg`, `tgn` | Zielt (`1`) oder zielt nicht (`0`); welcher Effekt zielt (`tools/zielt.py`) | `tgnDe` |
| `ct` | Kartentext (edisonformat.com) | `x` (offizieller deutscher Text), `ctDe` (Ersatz), `dn` (Nummern ①②③ für den deutschen Text, wenn er keine eigenen hat: ein Zeichen je Absatz, `1`–`9` setzt ①–⑨ davor, `-` keine Nummer, z. B. `-21`) |
| `r`, `er`, `erNote` | Rulings, Errata und Hinweis dazu (edisonformat.com, HTML) | `rDe`, `erDe` |
| `np`, `nr` | Edison-PSCT, Rulings (edisonformat.net) | `npDe`, `nrDe` |
| `ds` | Damage-Step-Teilschritte (Liste) | `dsDe` (gleiche Reihenfolge) |
| `y`, `yu` | ygoretroformat-Rulings `[[EN, ""], …]`, Quellseite | `yDe` (gleiche Reihenfolge) |
| `ar`, `au` | Archiv-Rulings `[[EN, ""], …]`, Quellseite | `arDe` (gleiche Reihenfolge) |
| `cp`, `cpu` | „Separate Regeln“: Ergänzungen aus dem Rule Compendium von edisonformat.net `[[EN, ""], …]`, die nicht in `nr` stehen, Quellseite (bei Ryko und Prohibition) | `cpDe` (gleiche Reihenfolge) |
| `pe` | Gedruckter Text vor der Errata (nur Englisch) | |
| `pg`, `nn`, `al` | Ruling-Seite auf edisonformat.com (Ziel des Quell-Links; Liste, wenn die Karte auf zwei Seiten steht), Name auf edisonformat.net (wenn anders), frühere Namen | |
| `g` | Gruppen-Eintrag | |

**FAQs:** `EDFAQ.items` in `faq-en.js` mit `i` (FAQ-Nummer), `c` (Karten), `t` (Themen), `q`, `s`, `a` (Frage, Situation, Antwort), `v` (1 = geprüft), Pflicht: `i`, `c`, `t`, `q`, `s`, `a`; deutsch in `EDFAQ_DE.items` in `faq-de.js` mit `i`, `qd`, `sd`, `ad`.

**Regelthemen:** `EDRULES.topics` mit `id`, `t` (Titel), `h` (HTML), `src` (Quelle), `tags` (FAQ-Themen), `old` (1 = älterer Eintrag), `net` (1 = Quell-Link bleibt bei edisonformat.net; ohne `net` und `old` führt ein Link auf dessen Compendium zu edisonrulings.org), Pflicht: `id`, `t`, `h`, `tags`; deutsch in `EDRULES_DE.topics` mit `id`, `td`, `hd`.

### ⚖️ Hinweis und Lizenz

Fan-Projekt ohne Verbindung zu Konami. Yu-Gi-Oh! ist eine Marke von Konami. Die Rulings stammen aus den oben genannten Community-Quellen.

**Lizenz:** Der eigene Code (`index.html`, `404.html`, `sw.js`, `data/css/`, `tools/`, `tests/`, `data/update/pruefung.py` und die Workflows) steht unter der [MIT-Lizenz](LICENSE). Die Inhalte in `data/js/` und `data/pdf/` (Rulings, Kartentexte, FAQs, Regelthemen, Dokumente und ihre Übersetzungen) fallen nicht darunter: Sie stammen aus den oben genannten Quellen und von Konami, deren Rechte gelten.

---

## 🇬🇧 English

### Features

**Search**
- **Live search** by German or English card name, by former card names, by community **abbreviations** (e.g. MST, LADD, DAD, JD, REDMD, BTH; list in `tools/abkuerzungen.py` and in the rule topic “Card Abbreviations & Sets”) and by **passcode** (from the first digit, with or without leading zero). With no results the page suggests similar names for typos (“Did you mean: Judgment Dragon”) and shows tips such as “Also search ruling text”. Clicking a suggestion or a card link shows the card even when a card filter or a deck list would hide it (the filter is reset). The `/` key jumps to the search box, `Esc` clears it.
- **Filters & View** (button below the search box): only cards with rulings or PSCT (default), also search ruling text (rulings, card texts, errata, Damage Step, archive and the card's FAQs, in German and English), expand all, filter by FAQ topic, filter by **card type** (monsters, spells, traps and their kinds such as Synchro or Quick-Play), **attribute**, **type** and **level** (while the first box is ticked, the numbers in the lists count only cards with rulings), sections stacked or side by side (the page remembers the layout; the panel is always closed when the page loads).
- **Check a deck list** (button under “Filters & View”): paste a list (“3 Judgment Dragon”, “Mystical Space Typhoon x2”, passcodes, headings such as “Side Deck”, “Monster Cards”, “Effect Monsters” or “Fusion” are fine), open a `.ydk` file or paste a `ydke://` link. The page checks the Edison banlist, copies (3 at most), deck size (Main 40–60, Extra and Side 15 at most) and whether Fusion and Synchro Monsters are in the Extra Deck, lists lines it did not recognise (with a suggestion for typos) and then shows only the cards from the list with all rulings and FAQs. The list stays saved in the browser; ✕ shows all cards again.
- **Direct links:** `https://rulings.edisonformat.app/#Sangan` opens a card, `#faq?i=<FAQ number>` an FAQ and `#rules/<topic>` a rule topic (e.g. `#rules/card-abbreviations`). The browser's back button works as usual.
- **Embed in another page** (e.g. the ruling window of a duel page): `https://rulings.edisonformat.app/?q=Sangan` (also `?card=`) opens the card already expanded. Inside a frame (`<iframe>`) of another page the site then shows **only the rulings of that card**: no title, tabs, search field, “Filters & View”, language switch, light/dark switch or footer, and no card text (Card Text, Edison-Accurate PSCT, printed text before errata), which the embedding page shows itself, and without the “Card Rulings” heading. Everything is set tighter, section titles and sources take one line each. If the name matches exactly, only that card is shown (not “Dark Magician Girl” for “Dark Magician”), without its name row with labels and without the info line (card type, stats, set, passcode), since the embedding page shows those itself: the window starts with “Go to:” and the jump buttons (.com, .net, ygoretro, FAQ), then the rulings. The embedding page sets language and colours in the address (`lang=`, `theme=`, see below); without them the window shows both languages and the device colours, not a choice remembered on the normal page. If several cards match, they are listed with their name rows. The embedding page can switch the card without reloading the frame: `frame.contentWindow.postMessage({ type: "EDISON_RULING_QUERY", query: "card name" }, "*")`. Links to rule and FAQ topics open the full site in a new tab, card links open the other card inside the frame. More options in the address: `embed=1` (slim view without a frame too), `embed=0` (normal page inside a frame too), `lang=de`, `lang=en` or `lang=both` (language) and `theme=dark` or `theme=light` (colours), e.g. `?q=Sangan&lang=de&theme=dark`, and `close=1`: the window then shows an × at the right end of the jump button row, and that row stays at the top while scrolling. Tapping it or pressing Esc sends `{ type: "EDISON_RULING_CLOSE" }` to the embedding page, which has to close its window itself (meant for a duel page that drops its own header with name and ×). Language and colours from the address are not remembered.

**Cards**
- **More than 3,600 cards** and 8 group entries (e.g. Spirit Monsters, Trap Monsters)
- **Info line** on every card: card type (for spells and traps the kind, e.g. Quick-Play Spell Card), for monsters **attribute, level, type, ATK/DEF**, release date, **first TCG set** (set name, card number, date), passcode, former names, abbreviation
- **Labels** at the top of every card (also when collapsed), properties first, then sources: status on the **Edison banlist** (Forbidden, Limited, Semi-Limited, Not allowed; the number of copies is in the tooltip), **🎯 Targets / Does not target** (per edisonrulings.org; on an open card it also says which effect targets), then the sources in the colours of their sections (**edisonformat.com** green, Errata red, Archive grey, **ygoretroformat** purple, **edisonformat.net** gold, **FAQ** blue with count). On phones the labels are set a little tighter, so from 375 px width every collapsed card needs two label rows at most
- **At the top of every opened card:** jump buttons to the sections (edisonformat.com, edisonformat.net, ygoretroformat, FAQ) in the colors of the labels, handy for long cards on phones. “ygoretroformat” jumps to the purple box and opens the section around it if it is collapsed. **At the very bottom:** **Share link** on the left (share menu on phones, clipboard on desktop; the link shows a preview with the card name in WhatsApp, Discord & co.), **Report an error** on the right. The browser tab shows the name of the opened card (the topic in Rules).
- **Sections by source**, colour-coded and collapsible one by one: **green** edisonformat.com (card text, pre-UTW rulings with “[REF]” source links, errata; “Source” leads to the ruling page the card is on, to both if it is on two, plus the errata page for errata), **gold** edisonformat.net (Edison PSCT, revised post-UTW rulings, Damage Step), **purple** ygoretroformat.com (further rulings), **grey** archive, **blue** FAQs from edisonrulings.org
- **Damage Step:** for more than 350 cards, the substep in which the effect activates (mandatory/optional, conditions)
- **Printed text before errata** for more than 40 cards (expandable, English only)
- **Archive** (grey box): a few official rulings from Konami's old card FAQ (Dec 2008/Jan 2009) and earlier edisonformat.net rulings (Oct 2023) that are only available on web.archive.org today
- **Markers** in the PSCT, explained at the bottom of the page: Ⓒ Condition, Ⓢ Summon (no Chain), Ⓤ Unclassified Effect, Ⓜ Maintenance Cost, Ⓛ Lingering Effect, ①②③ numbered effects

**FAQ tab**
- **More than 10,900 FAQs** on card interactions from edisonrulings.org, fully translated into German (the page shows the exact numbers)
- Search by card name, **abbreviation** (e.g. “MST”: all FAQs with Mystical Space Typhoon plus questions that mention MST; the page names the recognised card), ruling text or reference, filter “Must include specific card(s)” (abbreviations work there too) and filter by rule topic (multiple selection); “verified” marks FAQs verified on edisonrulings.org
- Card names in the text link to the card, in German and in English, with or without quotation marks, also plurals (“Dupe Frogs”) and abbreviations (“MST”, “LaDD”), and so do the rule topics.
- **Copy link** and **Report an error** on every FAQ. FAQs that belong to no Edison card are listed in the card search as “General FAQ (no specific card)”.

**Rules tab**
- 20 rule topics: pinned at the top below “Overview” the **Original Documents**, then in alphabetical order the Edison rule set (e.g. Priority, Missing the Timing, Battle Phase & Damage Step, Reading Card Text (PSCT), Trigger Effects in Edison Format, Gemini Monsters), **Time Rule** (45 minutes, 0-1-2-3 procedure, tiebreaker Duel, Sudden Death, with sources) and **Card Abbreviations & Sets** (every abbreviation with the English and German card name, plus the legal sets with code, name and release date, with a button for the own FAQ topic “Legal Sets”: 21 FAQs on which cards are legal). The **Original Documents**: rulebook 7.0 (Dec 2008) and 7.1 (Feb 2010), each in English and in an unofficial German translation, errata list, Konami's ruling documents for the sets of that time, Konami's gameplay FAQ and card FAQ and the tournament penalty guidelines valid as of April 1, 2010
- **Search box at the top of the rules menu:** finds topics by their German or English title and by their text (e.g. “Damage Step” or “Sangan”). Title matches come first, then topics with the term in the text, with the number of hits. The opened topic highlights the term; `Enter` opens the first match, `Esc` or ✕ clears the box, and the `/` key jumps into it on the rules page.
- Most topics have a button to the matching FAQs

**Site and app**
- View in **DE**, **EN** or **DE + EN** side by side (content and controls, the page remembers the choice)
- Optimized for **phone, tablet and desktop**, dark mode following the device setting or via the ☾ / ☀ switch at the top right (the page remembers the choice; if it equals the device setting, the device applies again), a “Back to top” button on phones
- On the first visit a **loading indicator** shows while the card data (about 2 MB) loads; FAQ and rules (about 2 MB) follow in the background
- **Installable as an app** (phone and desktop), then usable without internet, including the Konami tournament policy linked from “Time Rule”. The rulebook PDFs (almost 8 MB together) are only loaded when tapped and kept from then on: a rulebook opened once while online also opens offline afterwards; for one never opened, the app shows a short notice when offline. Shared card links (`/k/<card-name>/`) open the card in the app even without internet. A new version is downloaded in the background the next time you open the page, which then shows “New version available” with a reload button. The **As of** date is at the bottom of the page.
- **Link preview** with image when shared on WhatsApp, Discord & co., with its own title and description for every card (“Share link” button, address `https://rulings.edisonformat.app/k/<card-name>/`, redirects to the card right away)
- **Offline as a file:** download the repository (**Code** → **Download ZIP**), unzip it and double-click `index.html`. There is no app storage then, and “Copy link” copies the edisonrulings.org link. If the page cannot find its data files (e.g. when `index.html` is opened on its own), it shows a window where you can select the files from `data/js/`.
- **Report an error** on every card and every FAQ. At the very bottom of the page (below sources and date) is the **Contribute on GitHub** block. It is collapsed when the page opens (tap the heading to expand) and holds **Report an error**, **Report a Vulnerability (private)**, **Discussions** (questions and ideas) and **Pull Requests**. The labels follow the language selection.
- **Weekly source check** on GitHub: every Monday at 00:01 (German time); changes are written to text files in `data/update/` (see below)
- **Monthly link check** on GitHub: on the 1st of every month; dead links are listed in the issue “Tote Links gefunden” (see **Development**)

### Report errors and contribute
- **Found an error?** Open the card on the site and tap **Report an error** at the very bottom. A report opens on GitHub with the card and link already filled in; just write what is wrong and what would be correct, ideally with a source. For FAQs the button sits next to “Copy link”, for everything else use the one in the **Contribute on GitHub** block at the bottom of the page. Directly on GitHub: **Issues** → **New issue** → **Fehler melden · Report an error**. You need a free GitHub account.
- **Question or idea?** Expand **Contribute on GitHub** at the bottom of the page and tap **Discussions** to ask about rulings, suggest ideas for the site and chat.
- **Found a security vulnerability?** Please do not open an issue (issues are public); expand **Contribute on GitHub** at the bottom of the page and tap **Report a Vulnerability (private)** instead. A private form opens on GitHub that only you and the maintainer can see. What counts as a vulnerability is described in [`.github/SECURITY.md`](.github/SECURITY.md).
- **Change it yourself:** If you know GitHub, edit the files in `data/js/` and open a **pull request** (**Pull requests** tab of the repository, or **Pull Requests** at the bottom of the page). English texts are in `cards-en.js` and `faq-en.js`, German texts in `cards-de.js` and `faq-de.js` (see **Data fields**). Every pull request is tested automatically on GitHub (see **Development**).

### Sources
| Source | Content |
|---|---|
| [edisonformat.com](https://www.edisonformat.com) | Card text, historical rulings (pre-UTW) and errata |
| [edisonformat.net](https://edisonformat.net) | Revised rulings (post-UTW), Edison PSCT, banlist (March 2010), rules, Damage Step substeps, original documents |
| [edisonrulings.org](https://edisonrulings.org) | FAQ / card interactions, rule topics and “targets / does not target” per card |
| [ygoretroformat](https://ygoretroformat.com) | Additional rulings (no source cited; in case of conflict, edisonformat.net applies) |
| [web.archive.org](https://web.archive.org) | Archive: a few rulings from Konami's old card FAQ (2008/09) and earlier edisonformat.net rulings, gameplay FAQ and tournament penalties from Konami |
| [edisonformat.com/legal-sets](https://www.edisonformat.com/legal-sets.html) | Legal sets (in the rule topic “Card Abbreviations & Sets”) |
| [YGOPRODeck](https://ygoprodeck.com/) | First TCG set, attribute, level, type, ATK/DEF per card |
| [YGO_ProxyForge](https://github.com/GregorioCavulla/YGO_ProxyForge) | Printed text before errata (MIT license) |
| [Konami Europe, tournament policy 02/2010](data/pdf/KDE_YuGiOh_Policy1-0_EN.pdf) | Basis of “Time Rule”; the English original and the German translation are in `data/pdf/` |
| Konami, rulebook [7.0 (12/2008)](data/pdf/RULEBOOK7-0_EN.pdf) and [7.1 (02/2010)](data/pdf/RULEBOOK7-1_EN.pdf) | Linked from “Original Documents”, 7.0 also from “Time Rule”; unofficial German translations: [7.0](data/pdf/RULEBOOK7-0_DE.pdf), [7.1](data/pdf/RULEBOOK7-1_DE.pdf) |

Rulings, PSCT and FAQs are originally in English; the German version is translated by translators and AI. German card names and card texts come from the German card list.

### Install as an app

- **Android (Chrome):** Menu ⋮ → “Install app” or “Add to Home screen”
- **iPhone/iPad (Safari):** Share → “Add to Home Screen”
- **PC (Chrome/Edge):** Install icon at the right of the address bar

### 📁 Folder structure

```
index.html                  The page (HTML + JavaScript)
README.md                   This description
LICENSE                     MIT license for the code (see Disclaimer and license)
404.html                    Wrong address → start page after 10 s
sw.js                       Offline storage for the app
.gitignore                  Keep system and hidden files out
.gitattributes              Language stats without sw.js and dotfiles; PDFs binary
.prettierrc.json            Prettier settings (code format)
data/
  css/
    style.css               Page styles
    manifest.webmanifest    App name, icons, colors
  js/
    cards-en.js             Card data English + language-neutral fields
    cards-de.js             Card data German
    faq-en.js               FAQ and rules English
    faq-de.js               FAQ and rules German
  img/
    favicon.svg             Browser tab icon
    favicon-32.png          Browser tab icon (PNG)
    apple-touch-icon.png    iPhone home screen icon
    icon-192.png            App icon
    icon-512.png            App icon
    icon-maskable-512.png   App icon Android (full bleed)
    preview-klein.png       Share preview image (256×256, small preview)
    preview.png             Large preview image (1200×630), for GitHub “Social preview”
  pdf/                      Konami documents, linked from “Time Rule” and “Original Documents”
    KDE_YuGiOh_Policy1-0_EN.pdf  Tournament policy 02/2010, original (English)
    KDE_YuGiOh_Policy1-0_DE.pdf  German translation
    RULEBOOK7-0_EN.pdf      Rulebook 7.0 (12/2008), original (English)
    RULEBOOK7-0_DE.pdf      Unofficial German translation
    RULEBOOK7-1_EN.pdf      Rulebook 7.1 (02/2010), original (English)
    RULEBOOK7-1_DE.pdf      Unofficial German translation
  update/                   Weekly check (not used by the page)
    pruefung.py             Check script, runs on GitHub
    rulings.txt             Changed rulings, errata, banlist
    text.txt                Changed effect texts (card text, PSCT)
    faq.txt                 Changed FAQs and rule topics
    protokoll.txt           One line per check (automatic)
tools/                      Data tools (not used by the page)
  daten.py                  Read, check, write the data files
  seite_aktualisieren.py    Set VERSION in sw.js and the date
  legale_sets.py            Build the legal sets (section of “Card Abbreviations & Sets”)
  erstes_set.py             Add the first TCG set per card
  text_vor_errata.py        Add the printed text before errata
  abkuerzungen.py           Abbreviations (MST, LADD …) and the “Card Abbreviations & Sets” topic
  kartenwerte.py            Add attribute, type, level, ATK/DEF
  zielt.py                  Add “targets / does not target”
  vorschau_seiten.py        Build preview pages per card (k/), only when publishing
  karten_einzeln.py         Data file per card (data/karte/) for the embedded window, only when publishing
  texte_pruefen.py          Look for recurring typos
  links_pruefen.py          Look for dead links
tests/
  seite.test.mjs            Quick test of the page in Chrome
.github/                    Hidden folder for GitHub
  SECURITY.md               Report vulnerabilities privately
  dependabot.yml            Suggest newer action versions monthly
  workflows/
    rulings-pruefung.yml    Check rulings: Mondays 00:01
    links-pruefen.yml       Check links: 1st of every month
    seite-aktualisieren.yml After every upload: set new version
    seite-testen.yml        Quick test for pull requests and uploads
    seite-veroeffentlichen.yml After a passed check: put the site online
  ISSUE_TEMPLATE/
    fehler-melden.yml       “Report an error” form
    config.yml              Chooser on “New issue” with Discussions
```

`rulings.txt`, `text.txt` and `faq.txt` only exist when something changed. The folder `k/` (preview pages per card) only exists on the published site: the action **Seite veröffentlichen** builds it fresh every time, it is not in the repository (`.gitignore`). The saved state of the sources lives in its own branch `rulings-stand` (please do not delete it).

The page only needs `index.html`, `sw.js`, `404.html` and the `data/` folder with `css/`, `js/` and `img/` (plus `pdf/` for the PDFs linked from “Time Rule” and “Original Documents”), exactly as above. Only these files are put online by the action **Seite veröffentlichen**. `sw.js` must sit next to `index.html`, otherwise offline storage does not work. A new PDF in `data/pdf/` goes into `sw.js`, either in the list `FILES` (always offline) or `REGELBUECHER` (offline after the first opening); the quick test reports a missing one. `data/update/`, `tools/`, `tests/` and `.github/` are for the weekly check, the report form and maintenance (see **Development**).

### Weekly check

Every Monday at 00:01 (German time) the GitHub action **Rulings prüfen** (`.github/workflows/rulings-pruefung.yml`, script `data/update/pruefung.py`) compares the sources with the last saved state: edisonformat.com (ruling pages and errata), edisonformat.net (cards, PSCT, rulings, Damage Step, banlist), edisonrulings.org (FAQs, rule topics, topics) and ygoretroformat.com. Nothing is translated and nothing in `data/js/` is changed. If something changed, up to three text files appear in `data/update/` (`rulings.txt`: rulings from edisonformat.com/.net, errata, ygoretroformat, Damage Step, banlist; `text.txt`: card text and Edison PSCT, new or removed cards; `faq.txt`: FAQs and rule topics from edisonrulings.org) and a GitHub issue “Ruling-Änderungen vom …” notifies you. Only the file of an area with new changes is replaced, the others keep their open entries. The links in the issue point to exactly that run, so you can still find a version that has since been replaced. Only if the text files could not be saved do they not lead there; the issue then says so under **Achtung**.
- Each entry names the file in `data/js/`, the card (`"name"`) or FAQ (`"i"`), the field and the line. **ENGLISCH** shows OLD (ALT) and NEW (NEU) from the source; **DEUTSCH** shows the current German text, and the new spot holds `»HIER DEUTSCH EINTRAGEN«` for your translation.
- ALT and NEU are written exactly as in the file (`\"` = quotation mark, `\n` = line break). German „ “ quotes can be typed directly, straight quotes as `\"`. Work from the bottom up so the line numbers stay correct.
- The check always compares source with source, so your own corrections and hand-entered texts do not come back every week. If a source cannot be reached or a file in `data/js/` cannot be read (e.g. a forgotten `\"`), the run shows a red X, GitHub sends you an e-mail and the issue explains what is wrong. If you upload something while the check is running, it fetches your upload and saves afterwards; if that fails, you also get a red X and the same changes come back next week. If a card on edisonformat.net cannot be fetched once, the check keeps its old text and compares again next time.
- Not checked weekly: the archive, legal sets, first TCG set, printed text before errata and the own rule topics “Original Documents”, “Time Rule” and “Card Abbreviations & Sets” and the “Separate Rules” on cards (field `cp`). Legal sets, first set and printed text before errata can be refreshed with the tools in `tools/` (see **Development**).
- Running since 2026-12-22. The saved state lives in its own branch `rulings-stand` (visible top left under **main** ▾). It is not part of the site, and an upload to the main branch cannot delete it; do not delete that branch. Each run adds a line to `data/update/protokoll.txt`, which keeps the schedule active (GitHub otherwise switches it off after 60 days without changes in the repository). Start by hand: **Actions → Rulings prüfen → Run workflow**. The schedule is changed in `.github/workflows/rulings-pruefung.yml`; there is no longer a copy of it.

### Error and vulnerability reports via GitHub

All buttons lead to the repository [speedyexotica/YGO-Edison-Ruling](https://github.com/speedyexotica/YGO-Edison-Ruling); the address is set in `index.html` (search for `YGO-Edison-Ruling`).
- **Report an error** (on every card, every FAQ and at the bottom of the page) opens a new issue with the form `.github/ISSUE_TEMPLATE/fehler-melden.yml`. Title, card or FAQ and the link to the spot are already filled in; the form also asks what is wrong (ruling, translation, card text, card name, errata, banlist, FAQ, rules, site, other), for a description, a source and, for site problems, device and browser. Reports get the label `bug`. Once a report is dealt with, fix the spot in `data/js/` and close the issue with **Close issue**.
- **Discussions** is for questions and ideas; the form and the **New issue** chooser (`.github/ISSUE_TEMPLATE/config.yml`) point there.
- **Report a Vulnerability (private)** opens GitHub's private reporting form ([`security/advisories/new`](https://github.com/speedyexotica/YGO-Edison-Ruling/security/advisories/new)). Only the reporter and the maintainer can see the report. The policy is in [`.github/SECURITY.md`](.github/SECURITY.md); GitHub shows it in the **Security** tab and on **New issue**. New reports arrive by e-mail and are listed under **Security → Advisories**.
- **Pull Requests** opens the list of submitted changes.
- The labels follow the language selection: DE “Fehler melden”, “Sicherheitslücke melden (nicht öffentlich)”, “Diskussionen”, “Änderungsvorschläge”; EN “Report an error”, “Report a Vulnerability (private)”, “Discussions”, “Pull Requests”; DE+EN both, joined with “ - ”.
- The form and the chooser live only in `.github/ISSUE_TEMPLATE/`, because GitHub reads them only there. On a Mac the `.github` folder is hidden: ⌘⇧. (Command + Shift + Period) shows it in the Finder; on GitHub it is visible as usual.

### GitHub settings

The site needs these settings; all of them are switched on (as of 2026-12-23). Only a new repository needs them set again.

| Setting | Where | What for |
|---|---|---|
| **Workflow permissions: Read repository contents and packages permissions** (read-only) | Settings → Actions → General | Safe default for all actions. Rulings prüfen, Seite aktualisieren and Seite veröffentlichen request their write access themselves (`permissions:` in their workflow file); a new action without `permissions:` cannot change anything in the repository |
| **Issues** | Settings → General → Features | Error reports, weekly check notices |
| **Discussions** | Settings → General → Features | “Discussions” button |
| **Private vulnerability reporting** | Settings → Advanced Security ([direct link](https://github.com/speedyexotica/YGO-Edison-Ruling/settings/security_analysis)) | “Report a Vulnerability” button; without it the button leads to an error page |
| **GitHub Pages:** source **GitHub Actions**, custom domain `rulings.edisonformat.app` | Settings → Pages | Site at rulings.edisonformat.app, published only after a passed check (action Seite veröffentlichen). The domain comes from this setting alone; no `CNAME` file is needed |
| **Allow squash merging** (merge commits off) | Settings → General → Pull Requests | A pull request becomes one commit |
| **About:** description, website `https://rulings.edisonformat.app/`, topics | Gear icon next to “About” on the repository's start page | Short description and link to the site at the top right of the repository |
| **Social preview:** upload `data/img/preview.png` | Settings → General → Social preview → Edit → Upload an image | Preview image when someone shares the repository link (otherwise a GitHub image) |

### 🛠️ Development

- **The repository is the single source of the site.** The action **Seite veröffentlichen** puts the `main` branch online once it has passed the check. Make changes here directly: in the browser on GitHub (pencil icon), via pull request or with Git. Do not upload an older ZIP or an old clone over the files, or newer changes get lost; always get the latest state first (`git pull`). `.gitignore` keeps system files (`.DS_Store`, `Thumbs.db`, `desktop.ini`), `__pycache__/`, `node_modules/` and all hidden files (name starts with a dot) out when using Git or GitHub Desktop, except `.gitignore`, `.gitattributes`, `.github/` and `.prettierrc.json`; add a new hidden file that belongs in the repository there with `!`. Browser uploads ignore `.gitignore`: on a Mac, select the files inside a folder instead of dragging the whole folder, or a `.DS_Store` comes along.
- **New version for all visitors (automatic):** After every upload of `index.html`, `sw.js` or files in `data/css/`, `data/js/`, `data/img/`, `data/pdf/` or `tools/` to the main branch, the action **Seite aktualisieren** (`.github/workflows/seite-aktualisieren.yml`) checks the data files (readable, same cards in the same order in both languages, required fields of every FAQ and rule topic), computes `VERSION` in `sw.js` from the content of every file the app stores offline and sets the **As of** date at the bottom of the page. If anything changed it commits “Neue Fassung für Besucher (sw.js, Stand)”, and browsers and the installed app pick up the new version the next time they open. Never edit `VERSION` or the date by hand. If a data file is broken, the run turns red and names the file and line; nothing is published then (next point).
- **Publishing only after a passed check (automatic):** the action **Seite veröffentlichen** (`.github/workflows/seite-veroeffentlichen.yml`) puts the site online. It runs after every upload to the main branch, after every successful run of **Seite aktualisieren** and after every run of **Rulings prüfen** (their own commits start no action otherwise), and by hand via **Actions → Seite veröffentlichen → Run workflow**. Each run takes the latest state of `main`, checks the data files as above and checks that `VERSION` in `sw.js` matches the content. Only then does it build the preview pages per card (`k/<card-name>/`, `tools/vorschau_seiten.py`; if that fails, it publishes without them and shows a warning) and publish only the files of the site: `index.html`, `sw.js`, `404.html`, `data/css/`, `data/js/`, `data/img/`, `data/pdf/` and the preview pages. README, LICENSE, `tools/`, `tests/`, `data/update/` and the dotfiles stay on GitHub only. If the site ever needs a new folder, add it to the list in the step “Dateien der Seite zusammenstellen”; if a file that `sw.js` stores offline is missing from the package, the run turns red and publishes nothing. If a data file is broken, the run turns red and names the file and line, and all visitors keep getting the last checked version, including first-time visitors. If `VERSION` does not match yet because **Seite aktualisieren** is setting it, the run ends green with a notice and publishing follows right after. If **Seite aktualisieren** is not running (for example because its last run was red), the run turns red and asks you to start **Seite aktualisieren** again via **Run workflow**, so an old version does not stay online unnoticed. If a file listed under `FILES` in `sw.js` is missing, it turns red as well. This needs **Settings → Pages → Source: GitHub Actions**. With **Deploy from a branch**, GitHub publishes the main branch itself without the check, and the action only shows a warning.
- **Quick test (automatic):** the action **Seite testen** (`.github/workflows/seite-testen.yml`) runs for every pull request and after every upload of `index.html`, `sw.js`, `README.md` or files in `data/`, `tools/`, `tests/` or `.github/workflows/`: data check, a trial build of the preview pages per card (all folder names different), and the page in Chrome (list, search incl. German name, card details with first TCG set and printed text before errata, FAQ, rules, legal sets (the old link leads to “Card Abbreviations & Sets”), the Time Rule topic (all three languages, menu sorted A to Z, sources and own PDFs, tables on phones), the rulebook links in Original Documents, whether every link to an own PDF leads to an existing file in `data/pdf/` and every PDF there is listed in `sw.js`, language switch, the GitHub block at the bottom: collapsed, order, targets, labels, direct links, keyboard focus (also backwards under the sticky header), screen reader announcements, rules menu on phones, card links while a FAQ topic filter is set, source links of older rule topics, the links between the Priority and Ignition Effect Priority topics, source references (“[REF]”, “HERE”) as links, source links of cards (also two pages and errata), no double spaces in PSCT and .net rulings and of rule topics from edisonrulings.org, direct link to the general FAQ (also while the FAQ is still loading, with ruling text search), rulebooks without internet (saved after the first opening, otherwise the “only available online” notice, mistyped addresses lead to the start page, no script errors with the service worker), “Try again” after a dropped connection, the emergency loader, which reads selected files only as data and never runs code, abbreviations and “Did you mean” in the search, abbreviations in the FAQ search and the FAQ card filter (all three languages, “TT” not inside “Battle”), the Card Abbreviations & Sets topic, card links and “Did you mean” despite card filters or a deck list, card links in the English FAQ and rule texts (also plurals and abbreviations, not to the card itself), card links in the German FAQ texts (names without quotation marks, with an apostrophe or &, no lowercase words), card values in the info line, the labels at the top (targets, banlist, edisonformat.com), share link, jump buttons (also to the purple ygoretroformat box) and tab title, card filters (English in DE+EN, counts), deck list check (text, passcodes, `ydke://`, banlist, deck size, headings, Raimei/Rai-Mei), the embedded view (`?q=` in a foreign frame with only the rulings of the card without name row, info line or card text, language and light/dark switches, switching the card by message, rule and FAQ links in a new tab, `embed=0`/`embed=1`, `lang=`, `theme=`, ignoring the remembered choice, × with `close=1`, a message before the data has loaded), the light/dark switch and the `/` and `Esc` keys). No script errors allowed. In the same run, the job **Texte prüfen** (`tools/texte_pruefen.py`) looks for double spaces, spaces before commas, straight quotes and English card names in „…“ in the German texts, and for `http://` links. It is only a hint (findings as warnings in the run) and holds nothing up.
- **Link check (automatic, monthly):** the action **Links prüfen** (`.github/workflows/links-pruefen.yml`, script `tools/links_pruefen.py`) checks every link of the page and the data on the 1st of every month at 04:00 German time (at most one request per second and site). Dead links (404, 410, unknown address) go into the issue **Tote Links gefunden** (created or updated), which is closed once all links work again. Sites that block scripts (e.g. Pojo, Yugipedia, Fandom) only appear collapsed as “unclear”. Intentionally dead links (e.g. the closed forum duelistgroundz.com kept as a reference) are listed in `BEKANNT_TOT` in the script. By hand: **Actions → Links prüfen → Run workflow**.
- **Dependabot** (`.github/dependabot.yml`): checks once a month for newer versions of the actions (checkout, setup-node, upload-pages-artifact, deploy-pages) and then opens one bundled pull request with the new SHA and version comment. Nothing is applied on its own.
- **Data format:** every file in `data/js/` is a comment followed by lines `window.NAME=<JSON>;` (`EDCARDS` in `cards-en.js`, `EDCARDS_DE` in `cards-de.js`, `EDFAQ` and `EDRULES` in `faq-en.js`, `EDFAQ_DE` and `EDRULES_DE` in `faq-de.js`). JSON only, no JavaScript code: the emergency loader reads the files as JSON. `cards-en.js` and `cards-de.js` hold the same cards in the same order; German FAQs and rule topics belong to the English ones via `i` and `id`. The fields are listed under **Data fields** and in the comment at the top of each file.
- **Tools** (Python 3.11+, nothing else to install), run in the main folder as `python3 -I tools/<name>.py`:
  - `tools/daten.py`: check the data files only (also: only comments in the file header, only simple HTML in the texts, without events such as `onclick=`, without `<script>`/`<img>` and without `javascript:` links; allowed tags are listed in `HTML_TAGS`)
  - `tools/seite_aktualisieren.py`: same as the action (`--pruefen` only checks whether `VERSION` matches: exit 2 = no match, exit 1 = error)
  - `tools/legale_sets.py`: fetch the “Legal Sets” section of the rule topic “Card Abbreviations & Sets” again from edisonformat.com (`--datei X.html` uses a saved page; the “Card Abbreviations” section is kept as it is)
  - `tools/erstes_set.py`: fetch the first TCG set per card again from YGOPRODeck (`--quelle FOLDER` uses saved data)
  - `tools/text_vor_errata.py`: fetch the printed text before errata again from YGO_ProxyForge (`--datei X.json` uses a saved file)
  - `tools/abkuerzungen.py`: write the abbreviations listed in the script into the card data and rebuild the “Card Abbreviations” section of the rule topic “Card Abbreviations & Sets” (table DE + EN) and the FAQ topic “Legal Sets” (list `FAQ_SETS`) (new abbreviation: add it there and run the script)
  - `tools/kartenwerte.py`: fetch attribute, type, level, ATK/DEF again from YGOPRODeck (`--quelle FOLDER` uses a saved `cardinfo.json`)
  - `tools/zielt.py`: fetch “targets / does not target” again from edisonrulings.org (`--quelle FILE` uses a saved `cards.json`; reports notes without a German version)
  - `tools/vorschau_seiten.py`: write the preview pages per card to `k/` (`--pruefen` trial only; otherwise the action does it)
  - `tools/karten_einzeln.py`: write one data file per card to `data/karte/` so the embedded window loads a single card (`--pruefen` trial only; otherwise the action does it)
  - `tools/texte_pruefen.py`: check the German texts for recurring typos (intended spots in `ERLAUBT` in the script)
  - `tools/links_pruefen.py`: check all links (takes about 10 minutes; `--nur HOST` one site only)
  - **Windows:** use `py` instead of `python3` (e.g. `py -I tools/daten.py`). `seite_aktualisieren.py` needs `py -m pip install tzdata` once, because Windows has no time zone data (otherwise `ZoneInfoNotFoundError`). After a Git clone with Windows line endings (CRLF), `--pruefen` reports a different `VERSION`; that is harmless, the action computes it on GitHub.
  - **Mac:** the bundled `python3` is usually older than 3.11 (`python3 --version` shows it). Get a newer one from python.org or with Homebrew (`brew install python`). With Python from python.org, double-click **Install Certificates.command** in Applications → Python 3.x once, otherwise `legale_sets.py`, `erstes_set.py`, `text_vor_errata.py`, `kartenwerte.py`, `zielt.py` and `links_pruefen.py` stop with `CERTIFICATE_VERIFY_FAILED`.
- **Tests on your own computer** (Node.js 22 and Google Chrome): `npm install --no-save --prefix tests playwright-core@1.66.1`, then `node --test tests/seite.test.mjs`. For another Chrome or Chromium: `CHROME_PATH=/path/to/chrome node --test tests/seite.test.mjs`.
- **Code format:** `index.html`, `sw.js`, `data/css/style.css` and `tests/seite.test.mjs` use Prettier with `.prettierrc.json`: `npx prettier@3.10.3 --write index.html sw.js data/css/style.css tests/seite.test.mjs`. Do not run Prettier on `data/js/`.

### Data fields

Every card in `cards-en.js` has `name` (English name), `passcode` and `page`; in `cards-de.js` `name` (English name as a check) and `page`. Only fields the card actually has are present.

| `page` in `cards-en.js` | Content | `page` in `cards-de.js` |
|---|---|---|
| `en` | Name | `de` |
| `t`, `d` | Card type, release date YYYY-MM-DD | |
| `b` | Banlist: 0 Forbidden, 1 Limited, 2 Semi-Limited, 3 Not allowed | |
| `fs` | First TCG set `[card number, set, YYYY-MM-DD]` | |
| `ab` | Search abbreviations, e.g. `["MST"]` (`tools/abkuerzungen.py`) | |
| `at`, `ra`, `lv`, `ak`, `df` | Attribute (`LIGHT` …), type (`Dragon` …; for spells and traps the kind: `Quick-Play`, `Continuous` …), level, ATK, DEF (`-1` = “?”) (`tools/kartenwerte.py`) | |
| `tg`, `tgn` | Targets (`1`) or does not target (`0`); which effect targets (`tools/zielt.py`) | `tgnDe` |
| `ct` | Card text (edisonformat.com) | `x` (official German text), `ctDe` (fallback), `dn` (numbers ①②③ for the German text if it has none of its own: one character per paragraph, `1`–`9` puts ①–⑨ in front, `-` no number, e.g. `-21`) |
| `r`, `er`, `erNote` | Rulings, errata and a note on them (edisonformat.com, HTML) | `rDe`, `erDe` |
| `np`, `nr` | Edison PSCT, rulings (edisonformat.net) | `npDe`, `nrDe` |
| `ds` | Damage Step substeps (list) | `dsDe` (same order) |
| `y`, `yu` | ygoretroformat rulings `[[EN, ""], …]`, source page | `yDe` (same order) |
| `ar`, `au` | Archive rulings `[[EN, ""], …]`, source page | `arDe` (same order) |
| `cp`, `cpu` | “Separate Rules”: additions from the edisonformat.net Rule Compendium `[[EN, ""], …]` that are not in `nr`, source page (Ryko and Prohibition) | `cpDe` (same order) |
| `pe` | Printed text before errata (English only) | |
| `pg`, `nn`, `al` | Ruling page on edisonformat.com (target of the source link; a list if the card is on two pages), name on edisonformat.net (if different), former names | |
| `g` | Group entry | |

**FAQs:** `EDFAQ.items` in `faq-en.js` with `i` (FAQ number), `c` (cards), `t` (topics), `q`, `s`, `a` (question, situation, answer), `v` (1 = verified), required: `i`, `c`, `t`, `q`, `s`, `a`; German in `EDFAQ_DE.items` in `faq-de.js` with `i`, `qd`, `sd`, `ad`.

**Rule topics:** `EDRULES.topics` with `id`, `t` (title), `h` (HTML), `src` (source), `tags` (FAQ topics), `old` (1 = older entry), `net` (1 = source link stays on edisonformat.net; without `net` and `old`, a link to its compendium leads to edisonrulings.org), required: `id`, `t`, `h`, `tags`; German in `EDRULES_DE.topics` with `id`, `td`, `hd`.

### ⚖️ Disclaimer and license

Fan project, not affiliated with Konami. Yu-Gi-Oh! is a trademark of Konami. Rulings are taken from the community sources listed above.

**License:** the project's own code (`index.html`, `404.html`, `sw.js`, `data/css/`, `tools/`, `tests/`, `data/update/pruefung.py` and the workflows) is under the [MIT license](LICENSE). The content in `data/js/` and `data/pdf/` (rulings, card texts, FAQs, rule topics, documents and their translations) is not covered: it comes from the sources listed above and from Konami, whose rights apply.
