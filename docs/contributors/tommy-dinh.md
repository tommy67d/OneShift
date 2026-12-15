[← Contributors](README.md)

# Tommy Dinh , Matrikelnr.: 77202562350

## Meta-Goals

### Target grade
1.7


### Personal goals
In diesem Projekt möchte ich lernen, wie man eine Web App vollständig entwickelt. Vom Konzept bis zur Umsetzung und dabei eine Lösung für Nutzerprobleme und technischer Lösung finden.
Mein Ziel ist es sicher mit Git eigenständig umgehen zu können, dabei noch das Wissen aus Datenbanken zu verbinden, um unser Projekt zu entwickeln. Langfristig will ich dieses Wissen nutzen, um im Praktikum oder im späteren Beruf keine Probleme zu haben, wie man Git nutzt und eine Web App als Team entwickelt.

### Eidesstattliche Erklärung
## [Tommy Dinh, Matrikelnr.: 77202562350]

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
Die nicht vollständige Offenlegung genutzter KI-Systeme;
Jegliche Nutzung von Agentic AI.
Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.


## Vertical Feature Ownership

Ich war verantwortlich für das Feature Schichten anlegen und verwalten in OneShift.

Unternehmen schreiben Schichten aus, bearbeiten sie und sagen sie ab. Wiederkehrende Schichten speichern sie als Vorlage und schreiben sie daraus neu aus. Vergangene und abgesagte Schichten lassen sich erneut ausschreiben, das Formular ist dann vorausgefüllt. Unter „Meine Schichten“ sehen Unternehmen alle eigenen Schichten nach Status.

Die App prüft den Mindestlohn zum Datum der Schicht und lehnt einen Beginn in der Vergangenheit ab. Ist bereits jemand bestätigt, lassen sich Zeit, Ort und Lohn nicht mehr ändern. Liegt das Ende vor dem Beginn, gilt die Schicht als Nachtschicht und endet am nächsten Tag.

### Step-by-step walkthrough

**Vorbereitung**

1. Die App wie in der [README](../../README.md) starten und http://127.0.0.1:5000 öffnen.
2. Mit dem Testkonto `cafe@beispiel.de` / `oneshift-test` anmelden. Danach öffnet sich „Meine Schichten“ des Unternehmens.

**1. Schicht erstellen**

1. Im Menü auf „Schicht erstellen“ klicken. „Ort / Bezirk“ und „Stundenlohn (€)“ sind mit den Standardwerten aus dem Profil ausgefüllt (Kreuzberg, 15.00).
2. Eintragen: Titel „Service Abend“, Tätigkeit „Service“, von 18:00 bis 23:00, Stundenlohn `10`, 1 Person, Sprache „Deutsch“, Datum 24.07.2027. Auf „Speichern“ klicken. Die Schicht wird nicht gespeichert, beim Feld steht „Der Lohn liegt unter dem Mindestlohn.“
3. Den Stundenlohn auf `15` ändern, „Auch als Vorlage speichern“ ankreuzen und speichern. Es erscheint „Schicht veröffentlicht.“

**2. Vorlagen nutzen**

1. Im Menü auf „Vorlagen“ klicken. Dort stehen „Service Abend“ und „Service Brunch“ aus den Beispieldaten.
2. Bei „Service Abend“ auf „Ausschreiben“ klicken. Das Formular ist ausgefüllt, nur das Datum fehlt. Die Seite ohne Speichern verlassen.

**3. Schichten bearbeiten und absagen**

1. Im Menü auf „Meine Schichten“ klicken. Bei „Service Abend“ auf „Bearbeiten“ klicken, den Titel in „Service Abend lang“ ändern und speichern. Es erscheint „Schicht gespeichert.“
2. Bei „Service-Aushilfe Brunch“ auf „Bearbeiten“ klicken und den Stundenlohn ändern. Weil Sara schon bestätigt ist, erscheint „Zeit, Ort und Lohn sind fest, weil bereits jemand bestätigt ist.“
3. Bei „Service Abend lang“ auf „Absagen“ und dann auf „Wirklich absagen“ klicken. Es erscheint „Schicht abgesagt.“
4. Auf „Vergangen“ klicken. Dort stehen „Service Frühstück“ und die abgesagte Schicht, beide mit dem Knopf „Erneut ausschreiben“.

Die Nachtschicht und den Mindestlohn je nach Datum prüfen die Tests `test_create_shift_over_midnight` und `test_min_wage_depends_on_date` in `test_shifts.py`.

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell für Schichten und Vorlagen (`Shift`, `ShiftTemplate`) | [7a1f688](https://github.com/tommy67d/OneShift/commit/7a1f688) | [FSWD-Kurs: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Formulare für Schichten und Vorlagen (`ShiftTemplateForm`, `ShiftForm`) | [7535c66](https://github.com/tommy67d/OneShift/commit/7535c66), [eb90e24](https://github.com/tommy67d/OneShift/commit/eb90e24), [c5b671e](https://github.com/tommy67d/OneShift/commit/c5b671e), [52f8b1c](https://github.com/tommy67d/OneShift/commit/52f8b1c) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Hilfsfunktionen, die nur eigene Schichten und Vorlagen laden (`get_shift()`, `get_own_template()`) | [cf90950](https://github.com/tommy67d/OneShift/commit/cf90950), [457aba0](https://github.com/tommy67d/OneShift/commit/457aba0), [7144949](https://github.com/tommy67d/OneShift/commit/7144949) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Unternehmen nach dem Login zu „Meine Schichten“ weiterleiten | [947b9ef](https://github.com/tommy67d/OneShift/commit/947b9ef) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) |
| Übersicht „Meine Schichten“ mit Statusfilter (`GET /company/shifts`) | [da0b9b0](https://github.com/tommy67d/OneShift/commit/da0b9b0), [5016701](https://github.com/tommy67d/OneShift/commit/5016701) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) |
| Schicht erstellen, auch über Nacht und aus Vorlagen (`GET`, `POST /company/shifts/new`) | [a067485](https://github.com/tommy67d/OneShift/commit/a067485), [cb0bd19](https://github.com/tommy67d/OneShift/commit/cb0bd19) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) |
| Schicht bearbeiten mit Sperre nach der Bestätigung (`GET`, `POST /company/shifts/<id>/edit`) | [91bbf08](https://github.com/tommy67d/OneShift/commit/91bbf08) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) |
| Schicht absagen, Vorlagen anlegen, bearbeiten und löschen (`POST /company/shifts/<id>/cancel`, `/company/templates/...`) | [5431236](https://github.com/tommy67d/OneShift/commit/5431236) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Menüpunkte für Unternehmen | [e8be604](https://github.com/tommy67d/OneShift/commit/e8be604) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Seiten für Formular, Schichtübersicht und Vorlagen | [71bd087](https://github.com/tommy67d/OneShift/commit/71bd087), [b92fd4e](https://github.com/tommy67d/OneShift/commit/b92fd4e), [66e9dca](https://github.com/tommy67d/OneShift/commit/66e9dca), [3661c0e](https://github.com/tommy67d/OneShift/commit/3661c0e) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [FSWD-Kurs: HTML + CSS](https://hwrberlin.github.io/fswd/html-css.html) |
| Versuch: Vorlage als eigene Tabelle (Design Decision 03) | [dd.03-vorlage-als-schicht](https://github.com/tommy67d/OneShift/tree/dd.03-vorlage-als-schicht), [ca5bdb0](https://github.com/tommy67d/OneShift/commit/ca5bdb0) | [FSWD-Kurs: Design Decisions](https://hwrberlin.github.io/fswd/design-decisions.html) |
| Versuch: Schicht löschen statt absagen (Design Decision 04) | [dd.04-schicht-loeschen](https://github.com/tommy67d/OneShift/tree/dd.04-schicht-loeschen), [4d1c92b](https://github.com/tommy67d/OneShift/commit/4d1c92b) | [FSWD-Kurs: Design Decisions](https://hwrberlin.github.io/fswd/design-decisions.html) |

## Portfolio Ownership

Ich hatte Portfolio B in unserem Team mit 4 Personen

| Portfolio Task | Concrete Tasks at OneShift | Proof |
| :-- | :-- | :-- |
| App Scope | | |
| Synthesize discovery findings | Aus den Belegen die Probleme von Studierenden und Betrieben und die Lösungselemente ableiten. | [ffeb593](https://github.com/tommy67d/OneShift/commit/ffeb593), [ace6d4a](https://github.com/tommy67d/OneShift/commit/ace6d4a) |
| Maintain the value proposition | Value Proposition anlegen und um Zielgruppe, Sprachbarriere und geringen Aufwand für Betriebe erweitern. | [e2c4780](https://github.com/tommy67d/OneShift/commit/e2c4780), [841b011](https://github.com/tommy67d/OneShift/commit/841b011), [c694a6b](https://github.com/tommy67d/OneShift/commit/c694a6b), [742f277](https://github.com/tommy67d/OneShift/commit/742f277) |
| Control project scope | Target Scope anlegen und anpassen: Mehrsprachigkeit, Vorlagen und erneutes Ausschreiben aufnehmen, Hochschule und Wochentage aus dem Profil streichen, Unnötiges löschen. | [d4c34b9](https://github.com/tommy67d/OneShift/commit/d4c34b9), [c04ed09](https://github.com/tommy67d/OneShift/commit/c04ed09), [42b59d8](https://github.com/tommy67d/OneShift/commit/42b59d8), [f791edc](https://github.com/tommy67d/OneShift/commit/f791edc), [3a8888e](https://github.com/tommy67d/OneShift/commit/3a8888e), [2be7eca](https://github.com/tommy67d/OneShift/commit/2be7eca), [94577a7](https://github.com/tommy67d/OneShift/commit/94577a7) |
| Integrate the data model | Tabellen `Shift` und `ShiftTemplate` mit den Beziehungen zu `User` anlegen. | [7a1f688](https://github.com/tommy67d/OneShift/commit/7a1f688) |
| Discovery Process | Product Discovery: Vorlage, Design Challenge, Nutzerprobleme, Belege, Tests | [1086487](https://github.com/tommy67d/OneShift/commit/1086487), [0c4cb96](https://github.com/tommy67d/OneShift/commit/0c4cb96), [ce9af0a](https://github.com/tommy67d/OneShift/commit/ce9af0a), [ffeb593](https://github.com/tommy67d/OneShift/commit/ffeb593), [94bea89](https://github.com/tommy67d/OneShift/commit/94bea89), [ace6d4a](https://github.com/tommy67d/OneShift/commit/ace6d4a) |
| Localization & UI Consistency - DE to ENG | Übersetzungen DE nach EN für Konto, Navigation, Status, Knöpfe, Formulare, Tätigkeiten und Fehlermeldungen | [be3dcbb](https://github.com/tommy67d/OneShift/commit/be3dcbb), [be39628](https://github.com/tommy67d/OneShift/commit/be39628), [75d3f87](https://github.com/tommy67d/OneShift/commit/75d3f87), [5da00f8](https://github.com/tommy67d/OneShift/commit/5da00f8), [bf2cf3d](https://github.com/tommy67d/OneShift/commit/bf2cf3d), [f26b266](https://github.com/tommy67d/OneShift/commit/f26b266), [a0deb96](https://github.com/tommy67d/OneShift/commit/a0deb96) |
| Design Decision | Design Decisions 03 und 04, Vorlage für Design Decisions | [aad68dc](https://github.com/tommy67d/OneShift/commit/aad68dc), [8633033](https://github.com/tommy67d/OneShift/commit/8633033), [6469151](https://github.com/tommy67d/OneShift/commit/6469151) |
| Feature Collaboration: Hours, Ratings & Earnings | Mitarbeit am Feature „Stunden, Bewertungen und Verdienst“ Seiten für Verdienst, Bewertungen und Stunden | [7064ef0](https://github.com/tommy67d/OneShift/commit/7064ef0), [b84b119](https://github.com/tommy67d/OneShift/commit/b84b119), [0ed163e](https://github.com/tommy67d/OneShift/commit/0ed163e), [4ad634a](https://github.com/tommy67d/OneShift/commit/4ad634a), [0fe56a3](https://github.com/tommy67d/OneShift/commit/0fe56a3), [6344c11](https://github.com/tommy67d/OneShift/commit/6344c11) |

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | Claude | Hilfe bei Schichten über Mitternacht | `app.py` (Schichten, Vorlagen), `templates/company_shifts.html` | Asked how to handle night shifts that end after midnight. I used the explanation and wrote the date handling myself.<br><br>**Prompt:** Ich hab ein Problem mit Nachtschichten. Schicht hat Datum, Start und Ende. Wenn einer 22:00 - 03:00 einträgt ist das Ende vor dem Start und meine Validierung schlägt an. Wie krieg ich das hin das das Ende dann automatisch der nächste Tag ist? benutze datetime/timedelta |
| 02 | Claude | Prüfung der Übersetzungen DE/EN | `translations.py` | Asked Claude to check my English translations of the UI texts. I compared every suggestion and kept the wording that fits our app.<br><br>**Prompt:** sind die englischen übersetzungen so ok? nur sagen wenn was wirklich falsch ist |
| 03 | Claude | Hilfe bei der Verdienstübersicht | `templates/earnings.html` | Asked how to show sums and a list of completed shifts in a Jinja template. I built the page myself based on the answer.<br><br>**Prompt:** wie zeig ich in jinja ne tabelle mit allen abgeschlossenen schichten an + darunter die gesamtsumme (bootstrap 5) |
| 04 | Claude | Hilfe bei der Struktur der Product Discovery | `docs/product-discovery/` | Asked for feedback on how to structure user problems, evidence and tests. I wrote the content myself.<br><br>**Prompt:** Wir müssen eine Product Discovery machen (Design Challenge, Nutzerprobleme, Lösungselemente, Tests). Hab schon Belege gesammelt, weiß aber nicht wie ich das in Markdown sinnvoll verlinke. Idee wäre dass man bei jedem Problem direkt sieht welcher Beleg dazugehört. Wie würdest du das aufbauen? |
| 05 | Claude | Sprachliche Prüfung der Doku | `docs/01-value-proposition.md`, `docs/target-scope.md`, `docs/design-decisions/` (DD-03, DD-04) | Asked Claude to check grammar and wording. I reviewed the suggestions and applied changes myself.<br><br>**Prompt:** Grammatik check bitte, nix inhaltlich ändern |
| 06 | Claude | Einheitliche Markdown-Formatierung in Docs | `docs/product-discovery/`, `docs/design-decisions/` (DD-03, DD-04), `README.md` | Asked how to keep headings, tables, and relative file links consistent across multiple Markdown files.<br><br>**Prompt:** Unsere Markdown-Dateien im docs-Ordner sehen alle etwas unterschiedlich aus (Überschriften, Tabellen, Links). Kannst du mir eine kurze Checkliste für eine einheitliche Formatierung geben die ich abarbeite |

## Design Decisions that I led

- [03: Vorlagen als eigene Tabelle oder als markierte Schicht?](../design-decisions/dd-03.md)
- [04: Schicht absagen oder ganz löschen?](../design-decisions/dd-04.md)

