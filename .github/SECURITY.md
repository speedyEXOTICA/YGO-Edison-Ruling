# Sicherheitslücken melden · Reporting security vulnerabilities

## Deutsch

**Bitte melde Sicherheitslücken nicht öffentlich** (nicht als Issue, in den Discussions oder in einem Pull Request), sondern vertraulich über GitHub:

- auf der Seite [rulings.speedy-tools.info](https://rulings.speedy-tools.info/) ganz unten **Mitmachen auf GitHub** aufklappen und auf **Sicherheitslücke melden (nicht öffentlich)** tippen, oder
- hier im Repository oben den Reiter **Security** öffnen → **Report a vulnerability**, oder
- direkt: [Sicherheitslücke privat melden](https://github.com/speedyexotica/YGO-Edison-Ruling/security/advisories/new)

Die Meldung sehen nur du und der Betreiber. Dafür braucht man ein kostenloses GitHub-Konto.

### Was ist eine Sicherheitslücke?

Die Seite ist eine reine Webseite ohne Anmeldung, ohne Server-Programm und ohne gespeicherte Nutzerdaten. Gemeint ist zum Beispiel:

- Fremder Code läuft im Browser, etwa über Kartendaten, FAQ-Texte, die Adresse (alles nach `#`) oder das Notfall-Ladefenster
- Der Offline-Speicher der App (`sw.js`) liefert falsche oder fremde Dateien aus
- Eine GitHub Action (`.github/workflows/`) lässt sich missbrauchen, etwa um über einen Pull Request etwas ins Repository zu schreiben
- Ein Zugangsschlüssel oder Passwort ist versehentlich im Repository gelandet
- Ein Link auf der Seite führt auf eine schädliche Seite

**Keine Sicherheitslücke:** ein falsches oder fehlendes Ruling, ein Übersetzungsfehler oder ein Darstellungsfehler. Dafür bitte **Fehler melden** benutzen ([Vorlage](https://github.com/speedyexotica/YGO-Edison-Ruling/issues/new?template=fehler-melden.yml)). Fragen und Ideen gehören in die [Discussions](https://github.com/speedyexotica/YGO-Edison-Ruling/discussions). Probleme bei GitHub selbst oder bei den verlinkten Quellen (edisonformat.com, edisonformat.net und andere) bitte dort melden.

### Was in die Meldung gehört

- Was ist das Problem, und was könnte ein Angreifer damit tun?
- Wo genau: Link zur Stelle oder Datei und Zeile
- Schritte zum Nachstellen
- Browser und Gerät, falls wichtig

### Wie es weitergeht

Der Betreiber antwortet direkt in der Meldung, prüft sie und behebt die Lücke. Erst danach werden Einzelheiten veröffentlicht, auf Wunsch mit Nennung deines Namens. Bitte veröffentliche bis dahin selbst nichts darüber.

### Welche Fassung

Nur die aktuelle Fassung auf [rulings.speedy-tools.info](https://rulings.speedy-tools.info/) (Hauptzweig `main`). Die installierte App holt sich neue Fassungen beim nächsten Öffnen selbst.

## English

**Please do not report security vulnerabilities publicly** (not as an issue, in Discussions or in a pull request). Report them privately through GitHub instead:

- on the site [rulings.speedy-tools.info](https://rulings.speedy-tools.info/), expand **Contribute on GitHub** at the very bottom and tap **Report a Vulnerability (private)**, or
- open the **Security** tab of this repository → **Report a vulnerability**, or
- directly: [Report a vulnerability privately](https://github.com/speedyexotica/YGO-Edison-Ruling/security/advisories/new)

Only you and the maintainer can see the report. You need a free GitHub account.

### What counts as a vulnerability?

The site is a static web page with no login, no server-side program and no stored user data. Examples:

- Foreign code runs in the browser, for example through card data, FAQ texts, the address (everything after `#`) or the emergency file loader
- The app's offline storage (`sw.js`) serves wrong or foreign files
- A GitHub Action (`.github/workflows/`) can be abused, for example to write to the repository through a pull request
- An access key or password was committed to the repository by mistake
- A link on the site leads to a harmful page

**Not a vulnerability:** a wrong or missing ruling, a translation error or a display problem. Please use **Report an error** for those ([template](https://github.com/speedyexotica/YGO-Edison-Ruling/issues/new?template=fehler-melden.yml)). Questions and ideas go to [Discussions](https://github.com/speedyexotica/YGO-Edison-Ruling/discussions). Please report problems with GitHub itself or with the linked sources (edisonformat.com, edisonformat.net and others) to them.

### What to include

- What is the problem, and what could an attacker do with it?
- Where exactly: link to the spot, or file and line
- Steps to reproduce
- Browser and device, if relevant

### What happens next

The maintainer replies in the report, checks it and fixes the issue. Details are published only after the fix, crediting you if you like. Please do not publish anything about it before then.

### Supported version

Only the current version on [rulings.speedy-tools.info](https://rulings.speedy-tools.info/) (branch `main`). The installed app fetches new versions by itself the next time it is opened.
