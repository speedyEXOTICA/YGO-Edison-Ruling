# YGO Edison Rulings

**Alle Individual Card Rulings des Yu-Gi-Oh! Edison-Formats auf einer Seite, auf Deutsch und Englisch.**
**All individual card rulings of the Yu-Gi-Oh! Edison format in one place, in German and English.**

🌐 **Live:** https://rulings.speedy-tools.info/

---

## 🇩🇪 Deutsch

### Funktionen
- **Live-Suche** nach deutschem oder englischem Kartennamen und nach **Passcode** (ab der ersten Ziffer, mit oder ohne führende Null)
- **3.681 Karten** und 8 Gruppen-Einträge mit Kartentext (PSCT), Rulings und Errata
- **10.952 FAQs** zu Karten-Interaktionen, vollständig ins Deutsche übersetzt
- Anzeige **DE**, **EN** oder **DE + EN** nebeneinander
- **Edison-Bannliste** (Verboten, Limitiert, Semi-limitiert, Nicht erlaubt) an jeder Karte
- **Damage Step:** für 352 Karten, in welchem Teilschritt der Effekt aktiviert wird (verpflichtend/optional, Bedingungen)
- **Regeln-Reiter** mit dem Edison-Regelwerk, dem Thema „Ryko“ und Links zu den Originaldokumenten (Regelbuch April 2010, Errata-Liste, Konami-Ruling-Dokumente)
- Für **Smartphone, Tablet und PC** optimiert, mit Dunkelmodus
- **Als App installierbar** (Handy und PC) und danach auch ohne Internet nutzbar; Updates erscheinen beim nächsten Öffnen
- **Link-Vorschau** mit Bild beim Teilen in WhatsApp, Discord & Co.
- Läuft komplett offline: `index.html` per Doppelklick öffnen

### Quellen
| Quelle | Inhalt |
|---|---|
| [edisonformat.com](https://www.edisonformat.com) | Historische Rulings (Pre-UTW) |
| [edisonformat.net](https://edisonformat.net) | Überarbeitete Rulings (Post-UTW), Edison-PSCT, Regeln, Damage-Step-Teilschritte, Originaldokumente |
| [edisonrulings.org](https://edisonrulings.org) | FAQ / Karten-Interaktionen |
| [ygoretroformat](https://ygoretroformat.com) | Zusätzliche Rulings |

---

## 🇬🇧 English

### Features
- **Live search** by German or English card name and by **passcode** (from the first digit, with or without leading zero)
- **3,681 cards** and 8 group entries with card text (PSCT), rulings and errata
- **10,952 FAQs** on card interactions, fully translated into German
- View in **DE**, **EN** or **DE + EN** side by side
- **Edison banlist** (Forbidden, Limited, Semi-Limited, Not allowed) on every card
- **Damage Step:** for 352 cards, the substep in which the effect activates (mandatory/optional, conditions)
- **Rules tab** with the Edison rule set, the topic “Ryko” and links to the original documents (April 2010 rulebook, errata list, Konami ruling documents)
- Optimized for **phone, tablet and desktop**, with dark mode
- **Installable as an app** (phone and desktop), then usable without internet; updates show up the next time you open it
- **Link preview** with image when shared on WhatsApp, Discord & co.
- Works fully offline: just double-click `index.html`

### Sources
| Source | Content |
|---|---|
| [edisonformat.com](https://www.edisonformat.com) | Historical rulings (pre-UTW) |
| [edisonformat.net](https://edisonformat.net) | Revised rulings (post-UTW), Edison PSCT, rules, Damage Step substeps, original documents |
| [edisonrulings.org](https://edisonrulings.org) | FAQ / card interactions |
| [ygoretroformat](https://ygoretroformat.com) | Additional rulings |

---

## 📁 Ordnerstruktur / Folder structure

```
index.html                  Die Seite (HTML + JavaScript)                  / The page (HTML + JavaScript)
README.md                   Diese Beschreibung                             / This description
404.html                    Falsche Adresse → zur Startseite               / Wrong address → back to start page
manifest.webmanifest        App-Name, Symbole, Farben                      / App name, icons, colors
sw.js                       Offline-Speicher der App                       / Offline storage for the app
CNAME                       Eigene Domain rulings.speedy-tools.info        / Custom domain
.nojekyll                   Leer: GitHub Pages ohne Jekyll                 / Empty: GitHub Pages without Jekyll
data/
  css/
    style.css               Gestaltung der Seite                           / Page styles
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
```

Die Struktur muss so bleiben: `data/` liegt neben `index.html`, darin `css/style.css`, `js/` mit den vier Datendateien und `img/` mit den Bildern. `README.md`, `sw.js`, `manifest.webmanifest`, `404.html`, `CNAME` und `.nojekyll` liegen ebenfalls neben `index.html`.
Keep this structure: `data/` sits next to `index.html` and contains `css/style.css`, `js/` with the four data files and `img/` with the images. `README.md`, `sw.js`, `manifest.webmanifest`, `404.html`, `CNAME` and `.nojekyll` also sit next to `index.html`.

### Als App installieren / Install as an app
- **Android (Chrome):** Menü ⋮ → „App installieren“ bzw. „Zum Startbildschirm hinzufügen“ / Menu ⋮ → “Install app”
- **iPhone/iPad (Safari):** Teilen → „Zum Home-Bildschirm“ / Share → “Add to Home Screen”
- **PC (Chrome/Edge):** Installieren-Symbol rechts in der Adresszeile / Install icon at the right of the address bar

---

## ⚖️ Hinweis / Disclaimer

Fan-Projekt ohne Verbindung zu Konami. Yu-Gi-Oh! ist eine Marke von Konami. Die Rulings stammen aus den oben genannten Community-Quellen.
Fan project, not affiliated with Konami. Yu-Gi-Oh! is a trademark of Konami. Rulings are taken from the community sources listed above.
