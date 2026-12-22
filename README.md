# YGO Edison Rulings

**Alle Individual Card Rulings des Yu-Gi-Oh! Edison-Formats auf einer Seite, auf Deutsch und Englisch.**
**All individual card rulings of the Yu-Gi-Oh! Edison format in one place, in German and English.**

🌐 **Live:** https://speedyexotica.github.io/YGO-Edison-Ruling/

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
index.html          Die Seite (HTML + JavaScript)        / The page (HTML + JavaScript)
data/
  css/
    style.css       Gestaltung der Seite                 / Page styles
  js/
    cards-en.js     Kartendaten Englisch (Typ, Datum, Bannliste) / Card data English (type, date, banlist)
    cards-de.js     Kartendaten Deutsch                  / Card data German
    faq-en.js       FAQ und Regeln Englisch              / FAQ and rules English
    faq-de.js       FAQ und Regeln Deutsch               / FAQ and rules German
```

Die Struktur muss so bleiben: `data/` liegt neben `index.html`, darin `css/style.css` und `js/` mit den vier Datendateien.
Keep this structure: `data/` sits next to `index.html` and contains `css/style.css` and `js/` with the four data files.

---

## ⚖️ Hinweis / Disclaimer

Fan-Projekt ohne Verbindung zu Konami. Yu-Gi-Oh! ist eine Marke von Konami. Die Rulings stammen aus den oben genannten Community-Quellen.
Fan project, not affiliated with Konami. Yu-Gi-Oh! is a trademark of Konami. Rulings are taken from the community sources listed above.
