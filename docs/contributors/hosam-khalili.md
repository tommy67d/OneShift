[← Contributors](README.md)

# Hosam Khalili , Matrikelnr.: 77201177515


## Meta-Goals

### Target grade

1,7


### Personal goals

Ich möchte lernen, wie man eine vollständige Webanwendung mit Flask entwickelt, von der Datenbank bis zur Benutzeroberfläche. Außerdem möchte ich sicher im Umgang mit Git und GitHub im Team werden, besonders mit Branches und Pull Requests. Im Team möchte ich die Verantwortung für ein zentrales Feature unserer Plattform übernehmen und dafür sorgen, dass es zuverlässig funktioniert.

### Eidesstattliche Erklärung

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
Die nicht vollständige Offenlegung genutzter KI-Systeme;
Jegliche Nutzung von Agentic AI.
Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.


---
## Vertical Feature Ownership

Ich war verantwortlich für die Features \*\*Schicht-Feed und Buchung\*\* sowie \*\*Stunden, Bewertungen und Verdienst\*\* in OneShift.

Studierende sehen alle offenen Schichten, die noch in der Zukunft liegen, und filtern sie nach Datum, Bezirk, Tätigkeit, Mindest-Stundenlohn und Sprache. Auf der Detailseite sehen sie alle Angaben zur Schicht und den voraussichtlichen Verdienst und können die Schicht anfragen. Unter „Meine Schichten“ sehen sie ihre Anfragen nach Status und können sie bis 24 Stunden vor Beginn stornieren.

Bevor eine Anfrage gespeichert wird, prüft die App, ob die Schicht noch offen ist und in der Zukunft liegt, ob die Person sie schon angefragt hat, ob sie am Tag der Schicht immatrikuliert ist und ob sich die Zeit mit einer anderen Schicht überschneidet.Cl

Nach einer Schicht bestätigt das Unternehmen die gearbeiteten Stunden. Daraus berechnet die App den Lohn. Studierende tragen ihr Trinkgeld ein und sehen ihren gesamten Verdienst. Beide Seiten bewerten sich einmal pro Schicht mit 1 bis 5 Sternen, der Durchschnitt erscheint im Profil und neben dem Namen des Betriebs.

### Step-by-step walkthrough

**Vorbereitung**

1. Die App wie in der [README](../../README.md) starten und http://127.0.0.1:5000 öffnen.
2. Mit dem Testkonto `lena@beispiel.de` / `oneshift-test` anmelden. Danach öffnet sich die Seite „Offene Schichten“.

**1. Schichten finden und filtern**

1. Oben steht „Ergebnisse: 3“. Jede Schicht zeigt Titel, Betrieb, Tätigkeit, Bezirk, Sprache, Datum, Uhrzeit, freie Plätze und Stundenlohn.
2. Bei „Bezirk“ „Kreuzberg“ wählen und auf „Filter anwenden“ klicken. Es bleiben „Service-Aushilfe Brunch“ und „Küchenhilfe Mittag“.
3. Den Bezirk wieder auf „Alle Bezirke“ stellen, bei „Lohn ab (€/h)“ `15.5` eintragen und filtern. Es bleibt nur „Barhilfe Konzertabend“.

**2. Schicht ansehen und anfragen**

1. Die Filter zurücksetzen und bei „Service-Aushilfe Brunch“ auf „Details“ klicken. Dort stehen „Plätze: 1 von 2 frei“ und der voraussichtliche Verdienst von 90,00 € (6 Stunden zu je 15,00 €).
2. Auf „Schicht anfragen“ klicken. Die App wechselt zu „Meine Schichten“ und zeigt „Schicht angefragt. Das Unternehmen bestätigt deine Anfrage.“ Die Schicht steht dort mit dem Status „Angefragt“.
3. Auf den Titel der Schicht klicken. Statt des Knopfes steht jetzt „Du hast diese Schicht bereits angefragt.“

**3. Eigene Schichten verwalten**

1. Unter „Meine Schichten“ zwischen „Alle“, „Angefragt“, „Bestätigt“ und „Abgeschlossen“ wechseln. „Service Frühstück“ steht unter „Abgeschlossen“.
2. Auf „Service Frühstück“ klicken. Dort steht „Diese Schicht hat bereits begonnen.“, eine Anfrage ist nicht mehr möglich.
3. Bei „Service-Aushilfe Brunch“ auf „Stornieren“ und dann auf „Wirklich stornieren“ klicken. Es erscheint „Schicht storniert.“

**4. Stunden bestätigen und bewerten (als Unternehmen)**

1. Auf „Abmelden“ klicken und mit `cafe@beispiel.de` / `oneshift-test` anmelden.
2. Auf „Vergangen“ und bei „Service Frühstück“ auf „Anfragen und Stunden“ klicken. Dort steht Lena M. mit Kontaktdaten und dem Status „Abgeschlossen“.
3. Auf „Stunden bestätigen“ klicken, bei „Stunden“ `5.5` eintragen und speichern. Es erscheinen „Stunden bestätigt.“ und „Bestätigte Stunden: 5.50“.
4. Auf „Bewerten“ klicken, 5 Sterne wählen, als Kommentar „Sehr zuverlässig“ eintragen und speichern. Es erscheint „Bewertung gespeichert.“

**5. Verdienst, Trinkgeld und Bewertung (als Studierende)**

1. Abmelden und wieder mit `lena@beispiel.de` anmelden. Im Menü auf „Verdienst“ klicken. Dort stehen „Stunden: 5.50“, „Lohn: 82,50 €“ und „Gesamt: 82,50 €“ (5,5 Stunden zu je 15,00 €).
2. Auf „Trinkgeld eintragen“ klicken, `12` eintragen und speichern. Es erscheint „Trinkgeld gespeichert.“, die Summe steigt auf 94,50 €.
3. Im Menü auf „Meine Schichten“ und bei „Service Frühstück“ auf „Bewerten“ klicken. 4 Sterne wählen und speichern. Es erscheint „Bewertung gespeichert.“, der Knopf „Bewerten“ ist danach weg.
4. Im Menü auf „Profil“ klicken. Oben steht „★ 5.0 (1)“, unten unter „Bewertungen“ „5 von 5 Sternen – Sehr zuverlässig“.
5. Unter „Meine Schichten“ auf „Service Frühstück“ klicken. Neben „Café Lindenblatt“ steht jetzt „★ 4.0 (1)“.

Die Fälle, die sich mit den Beispieldaten nicht durchklicken lassen (Überschneidung, Immatrikulation, 24-Stunden-Grenze), prüfen die Tests `test_book_rejects_overlap_but_allows_adjacent`, `test_book_needs_enrolment_on_shift_day` und `test_cancel_until_24h_before` in `test_shifts.py`.

**Proof of ownership**

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Flask-Grundgerüst mit Datenbankanbindung | [ee8db6d](https://github.com/tommy67d/OneShift/commit/ee8db6d) | [FSWD-Kurs: Full-stack web development](https://hwrberlin.github.io/fswd/fswd-intro.html), [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Basis-Template, Übersetzungen und Formular-Grundlage | [c893a3c](https://github.com/tommy67d/OneShift/commit/c893a3c) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [FSWD-Kurs: HTML + CSS](https://hwrberlin.github.io/fswd/html-css.html) |
| Filterformular für den Feed (`ShiftFilterForm`) und Übersetzungen | [ba5223f](https://github.com/tommy67d/OneShift/commit/ba5223f) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Seiten für Feed, Detailansicht und „Meine Schichten“ | [bf04365](https://github.com/tommy67d/OneShift/commit/bf04365) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [FSWD-Kurs: HTML + CSS](https://hwrberlin.github.io/fswd/html-css.html) |
| Feed mit Filtern (`GET /shifts`), Detailseite (`GET /shifts/<id>`), Anfrage (`POST /shifts/<id>/book`) und Storno (`POST /bookings/<id>/cancel`) mit allen Prüfungen | [a9fc9d0](https://github.com/tommy67d/OneShift/commit/a9fc9d0) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Navigation für Studierende | [522facd](https://github.com/tommy67d/OneShift/commit/522facd) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Lohn, Verdienst und Durchschnittsbewertung im Datenmodell berechnen, Übersetzungen | [af68d06](https://github.com/tommy67d/OneShift/commit/af68d06) | [FSWD-Kurs: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Formulare und Routen: Stunden bestätigen (`GET`, `POST /company/bookings/<id>/hours`), bewerten (`/bookings/<id>/rate`, `/company/bookings/<id>/rate`), Verdienst (`GET /earnings`), Trinkgeld (`/bookings/<id>/tip`) | [4a172c6](https://github.com/tommy67d/OneShift/commit/4a172c6) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Mitarbeit von [Tommy Dinh](tommy-dinh.md): Seiten für Verdienst, Bewertungen und Stunden | [7064ef0](https://github.com/tommy67d/OneShift/commit/7064ef0), [b84b119](https://github.com/tommy67d/OneShift/commit/b84b119), [0ed163e](https://github.com/tommy67d/OneShift/commit/0ed163e), [4ad634a](https://github.com/tommy67d/OneShift/commit/4ad634a), [0fe56a3](https://github.com/tommy67d/OneShift/commit/0fe56a3), [6344c11](https://github.com/tommy67d/OneShift/commit/6344c11) | siehe Tommys Seite |
| Versuch: Buchung ohne Bestätigung (Design Decision 01) | [dd.01-sofort-buchen](https://github.com/tommy67d/OneShift/tree/dd.01-sofort-buchen), [454ae1f](https://github.com/tommy67d/OneShift/commit/454ae1f) | [FSWD-Kurs: Design Decisions](https://hwrberlin.github.io/fswd/design-decisions.html) |
| Versuch: Filtern in der Datenbank (Design Decision 02) | [dd.02-datenbank-filter](https://github.com/tommy67d/OneShift/tree/dd.02-datenbank-filter), [26b7e7b](https://github.com/tommy67d/OneShift/commit/26b7e7b) | [FSWD-Kurs: Design Decisions](https://hwrberlin.github.io/fswd/design-decisions.html) |

## Portfolio Ownership

Ich hatte Portfolio **C** in unserem Team mit **4 Personen**.

| Portfolio Task | Concrete Tasks at OneShift | Proof |
| :-- | :-- | :-- |
| **User Experience** | | |
| Maintain the central user journey | Dafür sorgen, dass Studierende ohne Umweg von der Anmeldung über den Feed und die Detailseite zur Anfrage und zu „Meine Schichten“ kommen. Den Ablauf in der README als Happy Path beschreiben. | [522facd](https://github.com/tommy67d/OneShift/commit/522facd), [a9fc9d0](https://github.com/tommy67d/OneShift/commit/a9fc9d0), [881e310](https://github.com/tommy67d/OneShift/commit/881e310) |
| Integrate navigation and page structure | Ein gemeinsames Basis-Template mit Navigation, Sprachwahl und Meldungen für alle Seiten, in dem jede Rolle nur ihre eigenen Menüpunkte sieht. | [c893a3c](https://github.com/tommy67d/OneShift/commit/c893a3c), [522facd](https://github.com/tommy67d/OneShift/commit/522facd) |
| Integrate forms and feedback | Gemeinsame Formular-Grundlage in `forms.py`, Erfolgs- und Fehlermeldungen beim Anfragen und Stornieren. | [c893a3c](https://github.com/tommy67d/OneShift/commit/c893a3c), [a9fc9d0](https://github.com/tommy67d/OneShift/commit/a9fc9d0) |
| Maintain UI terminology | Alle Texte der Oberfläche laufen über `_()` und das Wörterbuch in `translations.py`, damit dieselben Begriffe auf Deutsch und Englisch überall gleich heißen. | [c893a3c](https://github.com/tommy67d/OneShift/commit/c893a3c), [ba5223f](https://github.com/tommy67d/OneShift/commit/ba5223f) |
| Monitor code integration | Pull Requests zusammenführen, auch den von Malik. Die gelöschte Beispiel-Datenbank wiederherstellen, damit `main` wieder läuft. Einen Fehler im HTML einer fremden Seite beheben. | Merges [e5c6cf2](https://github.com/tommy67d/OneShift/commit/e5c6cf2), [9eab871](https://github.com/tommy67d/OneShift/commit/9eab871), [26cfb7b](https://github.com/tommy67d/OneShift/commit/26cfb7b), [38fa720](https://github.com/tommy67d/OneShift/commit/38fa720), Datenbank [a7fe0aa](https://github.com/tommy67d/OneShift/commit/a7fe0aa), HTML [94e2ecf](https://github.com/tommy67d/OneShift/commit/94e2ecf) |

### Weitere Beiträge

| Beitrag | Proof |
| :-- | :-- |
| Startanleitung in der README, Beispiel-Datenbank und Datenmodell-Seite | [881e310](https://github.com/tommy67d/OneShift/commit/881e310) |
| Design Decisions 01 und 02 mit Versuchen, Übersicht der Design Decisions | [40e6857](https://github.com/tommy67d/OneShift/commit/40e6857) |
| Ordnerstruktur `docs/` nach der Kursvorlage | [be41b08](https://github.com/tommy67d/OneShift/commit/be41b08), [104611c](https://github.com/tommy67d/OneShift/commit/104611c) |
| Bilder der Oberfläche für den Target Scope | [ba066a3](https://github.com/tommy67d/OneShift/commit/ba066a3), [f720022](https://github.com/tommy67d/OneShift/commit/f720022) |


# AI Directory

Übersicht, wer welchen Teil von OneShift umgesetzt hat und wo dabei KI als Hilfe genutzt wurde.

## Hosam Khalili

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | Claude | Image Generation (UI-Vorschau) | `docs/assets/`, `docs/target-scope.md` | Used AI to generate the UI preview images (A1–D3) for the target scope. I checked each screen against our planned features and corrected the labels myself.<br><br>**Prompt:**  wir machen ein uni projekt (OneShift, plattform wo cafés/bars kurzfristig studis für schichten finden). kannst du mir für den target scope einfache vorschaubilder von den seiten machen? eher wireframe, nix fancy. screens: login/registrierung, profil studi, profil unternehmen, meine schichten, schicht erstellen, schicht-feed mit filtern, detailseite, buchungsanfragen, stunden bestätigen, verdienstübersicht. bitte nur das was ich aufgezählt hab, keine extra features dazu erfinden |
| 02 | Claude | Hilfe beim Flask-Grundgerüst | `app.py`, `db.py`, `templates/base.html` | Asked Claude how to structure a small Flask app with a SQLite database and a shared base template. I used the answer as orientation and wrote the setup myself.<br><br>**Prompt:** flask + sqlite projekt, soll ich die db in eine eigene datei auslagern oder alles in app.py lassen? und wie mach ich nen befehl wie flask init-db |
| 03 | Claude | Hilfe beim Filtern der Schichten | `app.py` (Schicht-Feed, Buchung), `templates/shifts.html` | Asked how to combine several optional filters in a GET form. I compared the suggestion with our code and adapted the filter function myself.<br><br>**Prompt:** mein filterformular verliert nach dem absenden alle eingaben?? benutze GET und wtforms. und wie filter ich am besten wenn nicht alle felder ausgefüllt sind |
| 04 | Claude | Hilfe bei der Lohnberechnung | `app.py` (Stunden, Bewertungen, Verdienst) | Asked how to calculate earnings from worked hours without rounding errors. I reviewed the answer and implemented the logic myself.<br><br>**Prompt:** 5.5 * 13.90 in python gibt komische nachkommastellen, dezimal oder float? |
| 05 | Claude | Sprachliche Prüfung der Doku | `README.md`, `docs/02-data-model.md`, `docs/design-decisions/` (DD-01, DD-02) | Asked Claude to check grammar and wording of the README and my design decisions. I reviewed the suggestions and applied changes myself.<br><br>**Prompt:** kannst du rechtschreibung checken? inhalt bitte so lassen |

## Design Decisions that I led

HOSAM
- [01](../design-decisions/dd-01.md)
- [02](../design-decisions/dd-02.md)
