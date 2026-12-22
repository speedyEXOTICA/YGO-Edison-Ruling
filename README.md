# YGO Edison Rulings

**Alle Individual Card Rulings des Yu-Gi-Oh! Edison-Formats auf einer Seite, auf Deutsch und Englisch.**
**All individual card rulings of the Yu-Gi-Oh! Edison format in one place, in German and English.**

🌐 **Live:** https://rulings.speedy-tools.info/

---

## 🇩🇪 Deutsch

### Funktionen
- **Live-Suche** nach deutschem oder englischem Kartennamen und nach **Passcode** (ab der ersten Ziffer, mit oder ohne führende Null); ohne Treffer zeigt die Seite Tipps (z. B. auch im Ruling-Text suchen)
- **Kartenlinks:** `https://rulings.speedy-tools.info/#Sangan` öffnet die Karte direkt (auch der Link in jeder Fehlermeldung)
- **Über 3.600 Karten** und 8 Gruppen-Einträge mit Kartentext (PSCT), Rulings und Errata
- **Über 10.900 FAQs** zu Karten-Interaktionen, vollständig ins Deutsche übersetzt (die genauen Zahlen zeigt die Seite)
- **Erstes TCG-Set** an jeder Karte (Set-Code, Name, Erscheinungsdatum) und bei vielen Karten mit Errata der **gedruckte Text vor der Errata** (aufklappbar)
- Anzeige **DE**, **EN** oder **DE + EN** nebeneinander
- **Edison-Bannliste** (Verboten, Limitiert, Semi-limitiert, Nicht erlaubt) an jeder Karte
- **Damage Step:** für über 350 Karten, in welchem Teilschritt der Effekt aktiviert wird (verpflichtend/optional, Bedingungen)
- **Regeln-Reiter** mit dem Edison-Regelwerk, den **legalen Sets** (Code, Name, Erscheinungsdatum), dem Thema „Ryko“ und Links zu den Originaldokumenten (Regelbuch April 2010, Errata-Liste, Konami-Ruling-Dokumente)
- Für **Smartphone, Tablet und PC** optimiert, mit Dunkelmodus; beim ersten Aufruf zeigt eine **Ladeanzeige**, dass die Kartendaten (ca. 2 MB) geladen werden; FAQ und Regeln (ca. 2 MB) kommen danach im Hintergrund
- **Als App installierbar** (Handy und PC) und danach auch ohne Internet nutzbar; jede neue Fassung erscheint beim nächsten Öffnen von selbst (unten auf der Seite steht der **Stand**)
- **Link-Vorschau** mit Bild beim Teilen in WhatsApp, Discord & Co.
- **Fehler melden** an jeder Karte und jeder FAQ: öffnet auf GitHub eine Meldung, in der Karte und Link schon eingetragen sind; ganz unten auf der Seite (unter Quellen und Stand) steht der Block **Mitmachen auf GitHub · Contribute on GitHub**; er ist beim Öffnen der Seite zugeklappt, ein Tipp auf die Überschrift klappt ihn auf, mit **Fehler melden**, **Sicherheitslücke melden (nicht öffentlich)**, **Diskussionen** (Fragen und Ideen) und **Änderungsvorschläge** (Pull Requests); die Beschriftung folgt der Sprachauswahl (auf Englisch Report an error, Report a Vulnerability (private), Discussions, Pull Requests)
- Läuft komplett offline: `index.html` per Doppelklick öffnen
- **Wöchentliche Prüfung der Quellen** auf GitHub: jeden Montag um 00:01 Uhr; Änderungen landen als Textdateien in `data/update/` (siehe unten)

### Fehler melden und mitmachen
- **Fehler gefunden?** Auf der Seite die Karte öffnen und ganz unten auf **Fehler melden** tippen. Auf GitHub öffnet sich eine Meldung, in der Karte und Link schon stehen; du schreibst nur noch, was falsch ist und was richtig wäre, am besten mit Quelle. Bei FAQs steht der Knopf neben „Link kopieren“, für alles andere gibt es ihn unten auf der Seite. Direkt auf GitHub: **Issues** → **New issue** → **Fehler melden**. Dafür braucht man ein kostenloses GitHub-Konto.
- **Frage oder Idee?** Unten auf der Seite auf **Diskussionen** tippen. Dort kann man Fragen zu Rulings stellen, Ideen für die Seite vorschlagen und sich austauschen.
- **Sicherheitslücke gefunden?** Bitte nicht als Meldung (Issues sind öffentlich), sondern ganz unten auf der Seite **Mitmachen auf GitHub** aufklappen und auf **Sicherheitslücke melden (nicht öffentlich)** tippen. Auf GitHub öffnet sich ein vertrauliches Formular, das nur du und der Betreiber sehen. Was als Sicherheitslücke zählt, steht in [`.github/SECURITY.md`](.github/SECURITY.md).
- **Selbst ändern:** Wer sich mit GitHub auskennt, kann die Dateien in `data/js/` bearbeiten und auf GitHub einen **Pull Request** stellen (Reiter **Pull requests** im Repository oder unten auf der Seite **Änderungsvorschläge**). Englische Texte stehen in `cards-en.js` und `faq-en.js`, deutsche in `cards-de.js` und `faq-de.js`. Jeder Pull Request wird auf GitHub automatisch getestet (siehe **Entwicklung**).

### Quellen
| Quelle | Inhalt |
|---|---|
| [edisonformat.com](https://www.edisonformat.com) | Historische Rulings (Pre-UTW) |
| [edisonformat.net](https://edisonformat.net) | Überarbeitete Rulings (Post-UTW), Edison-PSCT, Regeln, Damage-Step-Teilschritte, Originaldokumente |
| [edisonrulings.org](https://edisonrulings.org) | FAQ / Karten-Interaktionen |
| [ygoretroformat](https://ygoretroformat.com) | Zusätzliche Rulings |
| [web.archive.org](https://web.archive.org) | Archiv: einzelne Rulings aus Konamis alter Card-FAQ (2008/09) und frühere Rulings von edisonformat.net, Regelbuch 7.1, Gameplay-FAQ und Turnierstrafen von Konami |
| [edisonformat.com/legal-sets](https://www.edisonformat.com/legal-sets.html) | Legale Sets |
| [YGOPRODeck](https://ygoprodeck.com/) | Erstes TCG-Set je Karte |
| [YGO_ProxyForge](https://github.com/GregorioCavulla/YGO_ProxyForge) | Gedruckter Text vor der Errata (MIT-Lizenz) |

---

## 🇬🇧 English

### Features
- **Live search** by German or English card name and by **passcode** (from the first digit, with or without leading zero); with no results the page shows tips (e.g. also search the ruling text)
- **Card links:** `https://rulings.speedy-tools.info/#Sangan` opens the card directly (also the link in every error report)
- **More than 3,600 cards** and 8 group entries with card text (PSCT), rulings and errata
- **More than 10,900 FAQs** on card interactions, fully translated into German (the page shows the exact numbers)
- **First TCG set** on every card (set code, name, release date) and, for many cards with errata, the **printed text before the errata** (expandable)
- View in **DE**, **EN** or **DE + EN** side by side
- **Edison banlist** (Forbidden, Limited, Semi-Limited, Not allowed) on every card
- **Damage Step:** for more than 350 cards, the substep in which the effect activates (mandatory/optional, conditions)
- **Rules tab** with the Edison rule set, the **legal sets** (code, name, release date), the topic “Ryko” and links to the original documents (April 2010 rulebook, errata list, Konami ruling documents)
- Optimized for **phone, tablet and desktop**, with dark mode; on the first visit a **loading indicator** shows while the card data (about 2 MB) loads; FAQ and rules (about 2 MB) follow in the background
- **Installable as an app** (phone and desktop), then usable without internet; every new version shows up by itself the next time you open it (the **As of** date is at the bottom of the page)
- **Link preview** with image when shared on WhatsApp, Discord & co.
- **Report an error** on every card and every FAQ: opens a report on GitHub with the card and link already filled in; at the very bottom of the page (below sources and date) the **Contribute on GitHub** block, collapsed when the page opens (tap the heading to expand), with **Report an error**, **Report a Vulnerability (private)**, **Discussions** (questions and ideas) and **Pull Requests**; the button labels follow the language selection
- Works fully offline: just double-click `index.html`
- **Weekly source check** on GitHub: every Monday at 00:01 (German time); changes are written to text files in `data/update/` (see below)

### Report errors and contribute
- **Found an error?** Open the card on the site and tap **Report an error** at the very bottom. A report opens on GitHub with the card and link already filled in; just write what is wrong and what would be correct, ideally with a source. For FAQs the button sits next to “Copy link”, for everything else use the one at the bottom of the page. Directly on GitHub: **Issues** → **New issue** → **Fehler melden · Report an error**. You need a free GitHub account.
- **Question or idea?** Tap **Discussions** at the bottom of the page to ask about rulings, suggest ideas for the site and chat.
- **Found a security vulnerability?** Please do not open an issue (issues are public); expand **Contribute on GitHub** at the very bottom of the page and tap **Report a Vulnerability (private)** instead. A private form opens on GitHub that only you and the maintainer can see. What counts as a vulnerability is described in [`.github/SECURITY.md`](.github/SECURITY.md).
- **Change it yourself:** If you know GitHub, edit the files in `data/js/` and open a **pull request** on GitHub (**Pull requests** tab of the repository, or **Pull Requests** at the bottom of the page). English texts are in `cards-en.js` and `faq-en.js`, German texts in `cards-de.js` and `faq-de.js`. Every pull request is tested automatically on GitHub (see **Development**).

### Sources
| Source | Content |
|---|---|
| [edisonformat.com](https://www.edisonformat.com) | Historical rulings (pre-UTW) |
| [edisonformat.net](https://edisonformat.net) | Revised rulings (post-UTW), Edison PSCT, rules, Damage Step substeps, original documents |
| [edisonrulings.org](https://edisonrulings.org) | FAQ / card interactions |
| [ygoretroformat](https://ygoretroformat.com) | Additional rulings |
| [web.archive.org](https://web.archive.org) | Archive: a few rulings from Konami's old card FAQ (2008/09) and earlier edisonformat.net rulings, rulebook 7.1, gameplay FAQ and tournament penalties from Konami |
| [edisonformat.com/legal-sets](https://www.edisonformat.com/legal-sets.html) | Legal sets |
| [YGOPRODeck](https://ygoprodeck.com/) | First TCG set per card |
| [YGO_ProxyForge](https://github.com/GregorioCavulla/YGO_ProxyForge) | Printed text before errata (MIT license) |

---

## 📁 Ordnerstruktur / Folder structure

```
index.html                  Die Seite (HTML + JavaScript)                  / The page (HTML + JavaScript)
README.md                   Diese Beschreibung                             / This description
404.html                    Falsche Adresse → zur Startseite               / Wrong address → back to start page
sw.js                       Offline-Speicher der App                       / Offline storage for the app
CNAME                       Eigene Domain rulings.speedy-tools.info        / Custom domain
.nojekyll                   Leer: GitHub Pages ohne Jekyll                 / Empty: GitHub Pages without Jekyll
.gitignore                  Mac-/Windows-Systemdateien nicht hochladen     / Keep Mac/Windows system files out
.prettierrc.json            Einstellungen für Prettier (Code-Format)       / Prettier settings (code format)
data/
  css/
    style.css               Gestaltung der Seite                           / Page styles
    manifest.webmanifest    App-Name, Symbole, Farben                      / App name, icons, colors
  js/
    cards-en.js             Kartendaten Englisch (Typ, Datum, Bannliste)   / Card data English (type, date, banlist)
    cards-de.js             Kartendaten Deutsch                            / Card data German
    faq-en.js               FAQ und Regeln Englisch                        / FAQ and rules English
    faq-de.js               FAQ und Regeln Deutsch                         / FAQ and rules German
  img/
    favicon.svg             Symbol im Browser-Tab                          / Browser tab icon
    favicon-32.png          Symbol im Browser-Tab (PNG)                    / Browser tab icon (PNG)
    apple-touch-icon.png    Symbol am iPhone-Startbildschirm               / iPhone home screen icon
    icon-192.png            App-Symbol                                     / App icon
    icon-512.png            App-Symbol                                     / App icon
    icon-maskable-512.png   App-Symbol Android (randlos)                   / App icon Android (full bleed)
    preview.png             Vorschaubild beim Teilen (1200×630)            / Share preview image (1200×630)
  update/                   Wöchentliche Prüfung (nicht für die Seite)     / Weekly check (not used by the page)
    pruefung.py             Prüfskript, läuft auf GitHub                   / Check script, runs on GitHub
    rulings-pruefung.yml    Vorlage zum Kopieren (Einrichtung Schritt 2)   / Template to copy (setup step 2)
    rulings.txt             Geänderte Rulings, Errata, Bannliste           / Changed rulings, errata, banlist
    text.txt                Geänderte Effekttexte (Kartentext, PSCT)       / Changed effect texts (card text, PSCT)
    faq.txt                 Geänderte FAQs und Regelthemen                 / Changed FAQs and rule topics
    protokoll.txt           Eine Zeile je Prüfung (automatisch)            / One line per check (automatic)
  github/                   Vorlage für GitHub (nicht für die Seite)       / Template for GitHub (not used by the page)
    fehler-melden.yml       Meldevorlage zum Kopieren (siehe unten)        / Report template to copy (see below)
    config.yml              Verweis auf Discussions zum Kopieren           / Link to Discussions, to copy
tools/                      Werkzeuge für die Daten (nicht für die Seite)  / Data tools (not used by the page)
  daten.py                  Datendateien lesen, prüfen, schreiben          / Read, check, write the data files
  seite_aktualisieren.py    VERSION in sw.js und Stand setzen              / Set VERSION in sw.js and the date
  legale_sets.py            Regelthema „Legale Sets“ erzeugen              / Build the “Legal Sets” rule topic
  erstes_set.py             Erstes TCG-Set je Karte eintragen              / Add the first TCG set per card
  text_vor_errata.py        Gedruckten Text vor der Errata eintragen       / Add the printed text before errata
tests/
  seite.test.mjs            Kurztest der Seite in Chrome                   / Quick test of the page in Chrome
.github/                    Versteckter Ordner für GitHub                  / Hidden folder for GitHub
  SECURITY.md               Sicherheitslücken privat melden                / Report vulnerabilities privately
  workflows/
    rulings-pruefung.yml    Zeitplan: montags 00:01 Uhr                    / Schedule: Mondays 00:01
    seite-aktualisieren.yml Nach jedem Hochladen: neue Fassung setzen      / After every upload: set new version
    seite-testen.yml        Kurztest bei Pull Requests und Uploads         / Quick test for pull requests and uploads
  ISSUE_TEMPLATE/
    fehler-melden.yml       Formular „Fehler melden“                       / “Report an error” form
    config.yml              Auswahl bei „New issue“ mit Discussions        / Chooser on “New issue” with Discussions
```
`rulings.txt`, `text.txt` und `faq.txt` gibt es nur, wenn sich etwas geändert hat. / These three files only exist when something changed.
Der gespeicherte Stand der Quellen liegt nicht in diesem Ordner, sondern im eigenen Branch `rulings-stand` (legt GitHub selbst an). / The saved state of the sources lives in its own branch `rulings-stand` (created by GitHub).

Die Struktur muss so bleiben: `data/` liegt neben `index.html`, darin `css/` mit `style.css` und `manifest.webmanifest`, `js/` mit den vier Datendateien und `img/` mit den Bildern. `README.md`, `sw.js`, `404.html`, `CNAME`, `.nojekyll` und `.gitignore` liegen ebenfalls neben `index.html`. `data/update/`, `data/github/`, `tools/`, `tests/` und `.github/` braucht die Seite nicht; sie sind für die wöchentliche Prüfung, die Meldevorlage und die Pflege (siehe **Entwicklung**). `sw.js` muss im Hauptordner bleiben, sonst funktioniert der Offline-Speicher nicht. `manifest.webmanifest` lag bis 22.12.2026 im Hauptordner; liegt dort noch eine alte Datei, kann sie gelöscht werden.
Keep this structure: `data/` sits next to `index.html` and contains `css/` with `style.css` and `manifest.webmanifest`, `js/` with the four data files and `img/` with the images. `README.md`, `sw.js`, `404.html`, `CNAME`, `.nojekyll` and `.gitignore` also sit next to `index.html`. The page does not need `data/update/`, `data/github/`, `tools/`, `tests/` or `.github/`; they are for the weekly check, the report template and maintenance (see **Development**). `sw.js` must stay in the main folder, otherwise offline storage does not work. `manifest.webmanifest` sat in the main folder until 2026-12-22; if an old copy is still there, it can be deleted.

### Wöchentliche Aktualisierung / Weekly updates
**Deutsch:** Jeden Montag um 00:01 Uhr (deutsche Zeit) vergleicht GitHub alle Quellen mit dem zuletzt gespeicherten Stand. Das macht das Skript `data/update/pruefung.py`, gestartet von `.github/workflows/rulings-pruefung.yml`. Es übersetzt nichts und ändert nichts an `data/js/`. Hat sich etwas geändert, legt es in `data/update/` bis zu drei Textdateien ab und eröffnet auf GitHub ein Issue „Ruling-Änderungen vom …“, über das du benachrichtigt wirst:

| Datei | Inhalt |
|---|---|
| `rulings.txt` | Card Rulings von edisonformat.com und edisonformat.net, Errata, ygoretroformat, Damage Step, Bannliste |
| `text.txt` | Kartentext (edisonformat.com) und Edison-PSCT (edisonformat.net), neue oder entfernte Karten |
| `faq.txt` | FAQs und Regelthemen von edisonrulings.org |

Eine Datei wird nur ersetzt, wenn es in ihrem Bereich neue Änderungen gibt; die anderen bleiben mit ihren noch offenen Einträgen liegen. Die Links im Issue zeigen immer genau den Stand dieser Prüfung, so findest du auch eine inzwischen ersetzte Fassung wieder. So liest du einen Eintrag:
- Er nennt die Datei in `data/js/`, die Karte (`"name"`) bzw. die FAQ (`"i"`), das Feld und die Zeile.
- **ENGLISCH** zeigt ALT und NEU aus der Quelle. **DEUTSCH** zeigt den jetzigen Text; an der neuen Stelle steht `»HIER DEUTSCH EINTRAGEN«` für deine Übersetzung.
- ALT und NEU stehen so da wie in der Datei: `\"` ist ein Anführungszeichen, `\n` ein Zeilenumbruch. Deutsche „ “ kannst du direkt schreiben, gerade Anführungszeichen als `\"`.
- Am besten von unten nach oben abarbeiten, dann stimmen die Zeilennummern weiter oben noch.

Verglichen wird immer Quelle mit Quelle. Deine eigenen Korrekturen und von Hand eingetragene Texte tauchen deshalb nicht jede Woche wieder auf. Ist eine Quelle nicht erreichbar oder lässt sich eine Datei in `data/js/` nicht lesen (zum Beispiel ein vergessenes `\"`), zeigt der Lauf ein rotes X, GitHub schickt dir eine E-Mail, und im Issue steht, was los ist. Lädst du genau während der Prüfung etwas hoch, holt sie deinen Upload nach und speichert danach; klappt das nicht, gibt es ebenfalls ein rotes X und dieselben Änderungen kommen nächste Woche wieder. Ist eine Karte bei edisonformat.net einmal nicht abrufbar, merkt sich die Prüfung ihren alten Text und vergleicht beim nächsten Mal weiter.

#### Einmalig auf GitHub einrichten (ca. 5 Minuten)
1. **Dateien hochladen:** den Inhalt dieses ZIPs wie gewohnt in dein Repository hochladen. Neu ist der Ordner `data/update/` mit `pruefung.py` und `rulings-pruefung.yml`.
2. **Zeitplan anlegen:** Repository öffnen → **Add file** → **Create new file**. Als Namen genau `.github/workflows/rulings-pruefung.yml` eintippen (die Schrägstriche legen die Ordner an). Den ganzen Inhalt von `data/update/rulings-pruefung.yml` hineinkopieren (mit TextEdit öffnen, alles markieren, kopieren) → **Commit changes…** → **Commit changes**. Der Ordner `.github` ist am Mac versteckt, deshalb dieser Weg statt Hochladen. Gibt es `.github/workflows/rulings-pruefung.yml` in deinem Repository schon, ist dieser Schritt erledigt.
3. **Schreiben erlauben:** **Settings** → links **Actions** → **General** → ganz unten bei **Workflow permissions** „**Read and write permissions**“ wählen → **Save**.
4. **Einmal von Hand starten:** Reiter **Actions** → links **Rulings prüfen** → rechts **Run workflow** → grüner Knopf **Run workflow**. Erscheint stattdessen ein Hinweis, dass Workflows ausgeschaltet sind, zuerst auf den grünen Knopf zum Einschalten klicken. Nach etwa 5 Minuten ist der Lauf grün, und der Ausgangsstand liegt im Branch `rulings-stand`. Ab jetzt läuft die Prüfung jeden Montag um 00:01 Uhr von selbst.

Danach gilt: Den gespeicherten Stand legt GitHub im eigenen Branch `rulings-stand` ab (oben links bei **main** ▾ zu sehen). Er gehört nicht zur Seite, und ein Upload in den Hauptzweig kann ihn nicht löschen; den Branch selbst bitte nicht löschen. Beim Hochladen eines neuen ZIPs die Ordner `.github/` und `data/update/` nicht löschen. GitHub schreibt nach jedem Lauf eine kurze Zeile in `data/update/protokoll.txt`; dadurch bleibt der Zeitplan aktiv (GitHub schaltet ihn sonst nach 60 Tagen ohne Änderung im Repository ab).

**Umstieg (wer die Prüfung schon eingerichtet hat, Stand 22.12.2026):** Bis jetzt lag der Stand in `.github/rulings-stand/` und wurde von einem Upload mitgelöscht. Einmal die Datei `.github/workflows/rulings-pruefung.yml` auf GitHub öffnen → Stift-Symbol → den ganzen Inhalt durch den von `data/update/rulings-pruefung.yml` ersetzen → **Commit changes**. Danach **Actions** → **Rulings prüfen** → **Run workflow**: Der Lauf legt den Branch `rulings-stand` mit einem neuen Ausgangsstand an (ein noch vorhandener alter Stand wird übernommen und aus dem Hauptzweig entfernt).

**English:** Every Monday at 00:01 (German time) GitHub compares all sources with the last saved state, using `data/update/pruefung.py` started by `.github/workflows/rulings-pruefung.yml`. Nothing is translated and nothing in `data/js/` is changed. If something changed, up to three text files appear in `data/update/`; only the file of an area with new changes is replaced, the others keep their open entries, and the links in the issue always point to exactly that run (`rulings.txt`: rulings from edisonformat.com/.net, errata, ygoretroformat, Damage Step, banlist; `text.txt`: card text and Edison PSCT, new or removed cards; `faq.txt`: FAQs and rule topics from edisonrulings.org) and a GitHub issue “Ruling-Änderungen vom …” notifies you.
- Each entry names the file in `data/js/`, the card (`"name"`) or FAQ (`"i"`), the field and the line. **ENGLISCH** shows OLD (ALT) and NEW (NEU) from the source; **DEUTSCH** shows the current German text, and the new spot holds `»HIER DEUTSCH EINTRAGEN«` for your translation.
- ALT and NEU are written exactly as in the file (`\"` = quotation mark, `\n` = line break). Work from the bottom up so the line numbers stay correct.
- One-time setup: (1) upload this ZIP as usual, (2) **Add file → Create new file** named `.github/workflows/rulings-pruefung.yml` with the content of `data/update/rulings-pruefung.yml`, (3) **Settings → Actions → General → Workflow permissions: Read and write permissions**, (4) **Actions → Rulings prüfen → Run workflow** once to save the starting state. The saved state lives in its own branch `rulings-stand`, so an upload to the main branch cannot delete it; do not delete that branch. Do not delete `.github/` or `data/update/` when uploading a new ZIP; each run adds a line to `data/update/protokoll.txt`, which keeps the schedule active. Already set up before 22.12.2026? Replace the content of `.github/workflows/rulings-pruefung.yml` with `data/update/rulings-pruefung.yml` once and click **Run workflow**.

### Fehlermeldungen über GitHub / Error reports via GitHub
**Deutsch:** Die Knöpfe **Fehler melden** (an jeder Karte, an jeder FAQ im FAQ-Reiter und unten auf der Seite) und **Diskussionen** (unten auf der Seite im Block „Mitmachen auf GitHub“) führen zum Repository [speedyexotica/YGO-Edison-Ruling](https://github.com/speedyexotica/YGO-Edison-Ruling). „Fehler melden“ öffnet ein neues Issue mit der Vorlage `.github/ISSUE_TEMPLATE/fehler-melden.yml`. Titel, Karte bzw. FAQ und Link zur Stelle sind schon eingetragen; das Formular fragt außerdem, was falsch ist (Ruling, Übersetzung, Kartentext, Kartenname, Errata, Bannliste, FAQ, Regeln, Seite, Sonstiges), nach einer Beschreibung und nach der Quelle. Meldungen bekommen das Label `bug` (gibt es in neuen Repositories schon). Die Knöpfe folgen der Sprachauswahl: DE „Fehler melden“, „Diskussionen“, „Änderungsvorschläge“, EN „Report an error“, „Discussions“, „Pull Requests“, DE+EN z. B. „Diskussionen - Discussions“. Die Liste aller Meldungen (auch die Issues der wöchentlichen Prüfung, „Ruling-Änderungen vom …“) steht auf GitHub im Reiter **Issues**, eingereichte Änderungen im Reiter **Pull requests**; dorthin führt auch der Knopf **Änderungsvorschläge** unten auf der Seite. Fragen und Ideen gehören in die **Discussions**; darauf verweisen das Formular und die Auswahl bei **New issue** (`.github/ISSUE_TEMPLATE/config.yml`).

**Einmalig einrichten (ca. 3 Minuten):**
1. **Vorlage anlegen:** Repository öffnen → **Add file** → **Create new file**. Als Namen genau `.github/ISSUE_TEMPLATE/fehler-melden.yml` eintippen (die Schrägstriche legen die Ordner an). Den ganzen Inhalt von `data/github/fehler-melden.yml` hineinkopieren (mit TextEdit öffnen, alles markieren, kopieren) → **Commit changes…** → **Commit changes**. Wie beim Zeitplan ist der Ordner `.github` am Mac versteckt, deshalb dieser Weg. Gibt es die Datei schon, ist der Schritt erledigt.
2. **Verweis auf Discussions anlegen:** genauso eine zweite Datei `.github/ISSUE_TEMPLATE/config.yml` mit dem Inhalt von `data/github/config.yml`.
3. **Issues und Discussions einschalten:** **Settings** → **General** → Abschnitt **Features** → Haken bei **Issues** (bei neuen Repositories schon gesetzt) und Haken bei **Discussions** (ist anfangs aus). Danach oben den Reiter **Discussions** öffnen; GitHub schlägt einen ersten Begrüßungsbeitrag vor, den einfach speichern.

Zum Testen auf der Seite eine Karte öffnen und **Fehler melden** antippen: Das Formular „Fehler melden · Report an error“ erscheint mit Titel, Karte und Link. Ist eine Meldung erledigt, die Stelle in `data/js/` korrigieren, hochladen und das Issue mit **Close issue** schließen. Die Adresse des Repositorys steht in `index.html` (Suche nach `YGO-Edison-Ruling`).

**English:** The buttons **Report an error** (on every card, on every FAQ in the FAQ tab and at the bottom of the page) and **Discussions** (at the bottom of the page in the “Contribute on GitHub” block) lead to the repository [speedyexotica/YGO-Edison-Ruling](https://github.com/speedyexotica/YGO-Edison-Ruling). “Report an error” opens a new issue with the template `.github/ISSUE_TEMPLATE/fehler-melden.yml`, with title, card or FAQ and link already filled in; the form also asks what is wrong, for a description and for a source. Reports get the label `bug`. **Discussions** is for questions and ideas; the form and the **New issue** chooser (`.github/ISSUE_TEMPLATE/config.yml`) point there. **Pull Requests** at the bottom of the page opens the list of submitted changes. One-time setup: (1) **Add file → Create new file** named `.github/ISSUE_TEMPLATE/fehler-melden.yml` with the content of `data/github/fehler-melden.yml`, (2) the same for `.github/ISSUE_TEMPLATE/config.yml` with the content of `data/github/config.yml`, (3) **Settings → General → Features**: tick **Issues** (on by default) and **Discussions** (off by default), then open the **Discussions** tab once and save the suggested welcome post. The repository address is set in `index.html` (search for `YGO-Edison-Ruling`).

### Sicherheitslücken privat melden / Reporting vulnerabilities privately
**Deutsch:** Der Knopf **Sicherheitslücke melden (nicht öffentlich)** unten auf der Seite (im Block „Mitmachen auf GitHub“, der beim Öffnen zugeklappt ist, zwischen **Fehler melden** und **Diskussionen**) öffnet auf GitHub das vertrauliche Meldeformular des Repositorys ([`security/advisories/new`](https://github.com/speedyexotica/YGO-Edison-Ruling/security/advisories/new)). Anders als ein Issue sehen die Meldung nur der Melder und der Betreiber; man braucht ein GitHub-Konto. Die Regeln dazu (was als Sicherheitslücke zählt, was in die Meldung gehört, wie es weitergeht) stehen in [`.github/SECURITY.md`](.github/SECURITY.md); GitHub zeigt sie im Reiter **Security** und bei **New issue** an. Auch das Formular „Fehler melden“ weist darauf hin. Die Beschriftung folgt der Sprachauswahl: DE „Sicherheitslücke melden (nicht öffentlich)“, EN „Report a Vulnerability (private)“, DE+EN beides mit „ - “.

**Einmalig einschalten (1 Minute):** Repository → **Settings** → in der linken Leiste unter **Security** auf **Advanced Security** → bei **Private vulnerability reporting** auf **Enable** ([direkt dorthin](https://github.com/speedyexotica/YGO-Edison-Ruling/settings/security_analysis)). Ohne diese Einstellung landen Besucher beim Knopf auf einer Fehlerseite. Neue Meldungen kündigt GitHub per E-Mail an; sie stehen im Reiter **Security** unter **Advisories**. Dort kann man nachfragen, die Lücke beheben und danach einen Sicherheitshinweis veröffentlichen oder die Meldung schließen.

**English:** The **Report a Vulnerability (private)** button at the bottom of the page (in the “Contribute on GitHub” block, collapsed when the page opens, between **Report an error** and **Discussions**) opens the repository's private reporting form on GitHub ([`security/advisories/new`](https://github.com/speedyexotica/YGO-Edison-Ruling/security/advisories/new)). Unlike an issue, only the reporter and the maintainer can see the report; a GitHub account is needed. The policy is in [`.github/SECURITY.md`](.github/SECURITY.md), shown by GitHub in the **Security** tab and on **New issue**; the “Report an error” form points there too. One-time setup: **Settings → Advanced Security** (sidebar, under **Security**) → **Private vulnerability reporting** → **Enable** ([direct link](https://github.com/speedyexotica/YGO-Edison-Ruling/settings/security_analysis)). Without it, visitors get an error page. GitHub sends an e-mail for new reports; they are listed under **Security → Advisories**.

### Systemdateien fernhalten (.gitignore) / Keep system files out
**Deutsch:** `.gitignore` sagt Git, welche Dateien nicht ins Repository gehören: `.DS_Store` (legt der Mac in jedem Ordner an), `Thumbs.db` und `desktop.ini` (Windows) sowie `__pycache__/` und `node_modules/` (entstehen bei Tests am eigenen Rechner). Am Mac ist die Datei wie `.github` versteckt, deshalb am einfachsten: **Add file** → **Create new file** → Name `.gitignore` → diesen Inhalt hineinkopieren → **Commit changes**:
```
.DS_Store
._*
Thumbs.db
desktop.ini
__pycache__/
node_modules/
```
Sie wirkt bei Git und GitHub Desktop. Beim Hochladen im Browser kommt eine `.DS_Store` trotzdem mit, wenn man einen ganzen Ordner hineinzieht; dann lieber die Dateien im Ordner markieren und hineinziehen. Die `.DS_Store`, die schon im Repository liegt, einmal löschen: auf GitHub anklicken → **⋯** → **Delete file** → **Commit changes**.

**English:** `.gitignore` keeps `.DS_Store` (Mac), `Thumbs.db`, `desktop.ini` (Windows), `__pycache__/` and `node_modules/` out of the repository when using Git or GitHub Desktop. It is hidden on a Mac, so create it with **Add file → Create new file** named `.gitignore` and the six lines above. Browser uploads of whole folders can still include `.DS_Store`; delete the one already in the repository via **⋯ → Delete file**.

### 🛠️ Entwicklung / Development
**Deutsch:**
- **Das Repository ist die einzige Quelle der Seite.** Änderungen werden direkt hier gemacht: im Browser auf GitHub (Stift-Symbol), per Pull Request oder mit Git. Ein älteres ZIP bitte nicht mehr über die Dateien hochladen, sonst gehen neuere Änderungen verloren.
- **Neue Fassung für alle Besucher (automatisch):** Nach jedem Hochladen von `index.html`, `sw.js` oder Dateien in `data/css/`, `data/js/`, `data/img/` oder `tools/` in den Hauptzweig startet GitHub die Action **Seite aktualisieren** (`.github/workflows/seite-aktualisieren.yml`). Sie prüft die Datendateien (lesbar, Deutsch und Englisch mit denselben Karten in derselben Reihenfolge), berechnet `VERSION` in `sw.js` aus dem Inhalt aller Dateien, die die App offline speichert, und setzt den **Stand** (unten auf der Seite) auf das heutige Datum. Hat sich etwas geändert, speichert sie einen kleinen Commit „Neue Fassung für Besucher (sw.js, Stand)“. Browser und installierte App holen die neue Fassung dann beim nächsten Öffnen von selbst. `VERSION` und Stand nie von Hand ändern. Ist eine Datendatei kaputt (z. B. ein fehlendes Komma), wird der Lauf rot und nennt Datei und Zeile; die Seite zeigt dann bis zur Korrektur die alte Fassung aus dem Offline-Speicher. Die Action braucht dieselbe Einstellung wie die wöchentliche Prüfung: **Settings → Actions → General → Workflow permissions: Read and write permissions**.
- **Kurztest (automatisch):** Die Action **Seite testen** (`.github/workflows/seite-testen.yml`) läuft bei jedem Pull Request und nach jedem Hochladen. Sie prüft die Datendateien, vergleicht `data/update/rulings-pruefung.yml` mit `.github/workflows/rulings-pruefung.yml` (beide müssen gleich sein) und öffnet die Seite in Chrome: Kartenliste, Suche, Kartendetails, FAQ, Regeln, Legale Sets, Sprachwahl, die GitHub-Knöpfe unten auf der Seite und das Notfall-Ladefenster (liest gewählte Dateien nur als Daten und führt nie Code aus).
- **Datenformat:** Jede Datei in `data/js/` besteht aus einem Kommentar oben und Zeilen `window.NAME=<JSON>;` (`EDCARDS`, `EDCARDS_DE`, `EDFAQ` und `EDRULES`, `EDFAQ_DE` und `EDRULES_DE`). Nur JSON, kein JavaScript-Code: Das Notfall-Ladefenster liest die Dateien als JSON. Die Felder einer Karte stehen im Kommentar oben in `cards-en.js`.
- **Werkzeuge** (Python 3.11 oder neuer, keine Installation nötig), im Hauptordner aufrufen:
  - `python3 -I tools/daten.py`: Datendateien nur prüfen
  - `python3 -I tools/seite_aktualisieren.py`: dasselbe wie die Action (mit `--pruefen` nur prüfen, ob `VERSION` passt)
  - `python3 -I tools/legale_sets.py`: Regelthema „Legale Sets“ neu von edisonformat.com holen
  - `python3 -I tools/erstes_set.py`: erstes TCG-Set je Karte neu von YGOPRODeck holen
  - `python3 -I tools/text_vor_errata.py`: gedruckten Text vor der Errata neu von YGO_ProxyForge holen
- **Tests am eigenen Rechner** (Node.js 22 und Google Chrome): `npm install --no-save --prefix tests playwright-core@1.66.1`, danach `node --test tests/seite.test.mjs`. Für einen anderen Chrome oder Chromium: `CHROME_PATH=/pfad/zu/chrome node --test tests/seite.test.mjs`.
- **Code-Format:** `index.html`, `sw.js` und `data/css/style.css` sind mit Prettier formatiert (Einstellungen in `.prettierrc.json`): `npx prettier@3.10.3 --write index.html sw.js data/css/style.css tests/seite.test.mjs`. Die Dateien in `data/js/` nicht mit Prettier formatieren.

**English:**
- **The repository is the single source of the site.** Make changes here directly: in the browser on GitHub (pencil icon), via pull request or with Git. Please do not upload an older ZIP over the files any more, or newer changes get lost.
- **New version for all visitors (automatic):** After every upload of `index.html`, `sw.js` or files in `data/css/`, `data/js/`, `data/img/` or `tools/` to the main branch, the action **Seite aktualisieren** (`.github/workflows/seite-aktualisieren.yml`) checks the data files, computes `VERSION` in `sw.js` from the content of every file the app stores offline and sets the **As of** date at the bottom of the page. If anything changed it commits “Neue Fassung für Besucher (sw.js, Stand)”, and browsers and the installed app pick up the new version the next time they open. Never edit `VERSION` or the date by hand. If a data file is broken, the run turns red and names the file and line; the site keeps showing the previous version until it is fixed. It needs the same setting as the weekly check (**Read and write permissions**).
- **Quick test (automatic):** the action **Seite testen** (`.github/workflows/seite-testen.yml`) runs for every pull request and after every upload: data check, `data/update/rulings-pruefung.yml` must equal `.github/workflows/rulings-pruefung.yml`, and the page in Chrome (list, search, card details, FAQ, rules, legal sets, language switch, the GitHub buttons at the bottom, and the emergency loader, which reads selected files only as data and never runs code).
- **Data format:** every file in `data/js/` is a comment followed by lines `window.NAME=<JSON>;`. JSON only, no JavaScript code. The card fields are listed in the comment at the top of `cards-en.js`.
- **Tools** (Python 3.11+, nothing to install), run in the main folder: `tools/daten.py` (check only), `tools/seite_aktualisieren.py` (same as the action; `--pruefen` only checks `VERSION`), `tools/legale_sets.py`, `tools/erstes_set.py`, `tools/text_vor_errata.py` (refresh legal sets, first TCG set, printed text before errata), each as `python3 -I tools/<name>.py`.
- **Tests on your own computer** (Node.js 22 and Google Chrome): `npm install --no-save --prefix tests playwright-core@1.66.1`, then `node --test tests/seite.test.mjs` (other Chrome or Chromium: set `CHROME_PATH`).
- **Code format:** `index.html`, `sw.js` and `data/css/style.css` use Prettier with `.prettierrc.json`: `npx prettier@3.10.3 --write index.html sw.js data/css/style.css tests/seite.test.mjs`. Do not run Prettier on `data/js/`.

### Als App installieren / Install as an app
- **Android (Chrome):** Menü ⋮ → „App installieren“ bzw. „Zum Startbildschirm hinzufügen“ / Menu ⋮ → “Install app”
- **iPhone/iPad (Safari):** Teilen → „Zum Home-Bildschirm“ / Share → “Add to Home Screen”
- **PC (Chrome/Edge):** Installieren-Symbol rechts in der Adresszeile / Install icon at the right of the address bar

---

## ⚖️ Hinweis / Disclaimer

Fan-Projekt ohne Verbindung zu Konami. Yu-Gi-Oh! ist eine Marke von Konami. Die Rulings stammen aus den oben genannten Community-Quellen.
Fan project, not affiliated with Konami. Yu-Gi-Oh! is a trademark of Konami. Rulings are taken from the community sources listed above.
