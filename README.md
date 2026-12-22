<div align="center">

<img src="data/img/favicon.ico" width="64" alt="Logo">

# Yu-Gi-Oh! Passcode Scanner · Edison

**Karte vor die Kamera halten und sofort sehen, ob sie im Edison-Format erlaubt ist.**

![Statisch](https://img.shields.io/badge/Hosting-GitHub%20Pages-222?logo=github)
![Offline-OCR](https://img.shields.io/badge/OCR-Tesseract.js%207-blue)
![Datenschutz](https://img.shields.io/badge/Kamerabild-bleibt%20lokal-success)
![Mobil](https://img.shields.io/badge/optimiert%20f%C3%BCr-Smartphones-orange)

</div>

---

## ✨ Funktionen

- 📷 **Passcode-Scan** – liest per Handykamera den 8-stelligen Passcode unten links auf der Karte
- ✅ **Edison-Prüfung** – Banliste, Erscheinungsdatum und Errata auf einen Blick
- 🔎 **Suche** – Karten auch über den deutschen oder englischen Namen finden
- 📜 **Errata** – zeigt den Edison-Text, auch bei Alternativ-Artworks
- 🔗 **Rulings** – direkter Link auf [edisonrul.ing](https://edisonrul.ing/)

## 🔒 Datenschutz

Alles läuft im Browser. Texterkennung, Kartendaten und Kartenbilder liegen im Repository.
Das Kamerabild wird **weder gespeichert noch übertragen**. Nur der Link „Rulings auf edisonrul.ing“
und die optionale Weiterleitung führen auf eine externe Seite.

## 📁 Ordnerstruktur

```
/
├── index.html              Seite mit Layout (CSS) und Sicherheitsrichtlinie (CSP)
├── README.md               diese Beschreibung
└── data/
    ├── js/
    │   ├── app.js          Programmlogik, Banliste und Edison-Errata
    │   └── edison-cards.json   Kartendaten (Passcode, Namen, Typ, Datum, Text)
    ├── img/
    │   ├── favicon.ico
    │   └── cards_small/    Kartenbilder (Dateiname = Passcode ohne führende Nullen, .webp)
    └── ocr-offline/        Tesseract.js 7.0.0, WASM-Kern, Sprachdaten, Lizenzen
```

## 📚 Quellen und Lizenzen

| Was | Quelle |
|---|---|
| Banliste und Errata | [edisonformat.com](https://www.edisonformat.com/) |
| Rulings | [edisonrul.ing](https://edisonrul.ing/) |
| Texterkennung | Tesseract.js, Apache License 2.0 – siehe `data/ocr-offline/LIZENZEN.txt` |

> [!NOTE]
> Die deutschen Errata-Texte sind eigene Übersetzungen der englischen Texte von edisonformat.com, keine offiziellen Drucke.

---

<sub>Yu-Gi-Oh! ist eine Marke von Konami. Dies ist ein inoffizielles Fanprojekt ohne Verbindung zu Konami.</sub>
