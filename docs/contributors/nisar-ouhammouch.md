-[← Contributors](README.md)

# Nisar Ouhammouch , Matrikelnr.: 

## Meta-Goals

### Target grade

2,0

### Personal goals

In diesem Projekt möchte ich lernen, ein relationales Datenmodell zu entwerfen und eine REST-API mit JSON bereitzustellen. Ich will verstehen, wie Tabellen wie Nutzer, Schichten und Buchungen sinnvoll miteinander verknüpft werden und wie die App diese Daten über eine saubere Schnittstelle ausliefert.
Außerdem möchte ich sicher mit Git im Team arbeiten können, also mit Branches, Pull Requests und dem Lösen von Merge-Konflikten. Dieses Wissen will ich später im Praktikum und im Beruf nutzen, um mich schnell in bestehende Projekte und Teams einzuarbeiten.

Eidesstattliche Erklärung
Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe; Die nicht vollständige Offenlegung genutzter KI-Systeme; Jegliche Nutzung von Agentic AI. Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

## Vertical Feature Ownership

Ich war verantwortlich für das Feature **Anfragen verwalten und REST-API** in OneShift.

Unternehmen sehen zu jeder Schicht, wer sie angefragt hat, und bestätigen oder lehnen die Anfrage ab. Sind alle Plätze vergeben, gilt die Schicht als besetzt und verschwindet aus dem Feed. E-Mail und Telefon der Person sieht das Unternehmen erst nach der Bestätigung.

Über eine REST-API lassen sich offene Schichten und die eigenen Buchungen als JSON abrufen. Die API benutzt dieselben Filter und Regeln wie die Webseite.

### Step-by-step walkthrough

**Vorbereitung**

1. Die App wie in der [README](../../README.md) starten und http://127.0.0.1:5000 öffnen.
2. Mit dem Testkonto `cafe@beispiel.de` / `oneshift-test` anmelden.

**1. Anfragen bearbeiten**

1. Unter „Meine Schichten“ steht bei „Küchenhilfe Mittag“ „Neue Anfragen: 1“. Auf „Anfragen und Stunden“ klicken.
2. Dort steht die Anfrage von Sara A. mit „Englisch: Muttersprache“ und dem Status „Angefragt“, aber ohne Kontaktdaten.
3. Auf „Bestätigen“ klicken. Es erscheint „Anfrage bestätigt.“ Jetzt steht dort „Kontakt: sara@beispiel.de“, und oben „1 von 2 besetzt“.

**2. REST-API (`GET /api/shifts` und `GET /api/bookings`)**

1. Auf „Abmelden“ klicken und http://127.0.0.1:5000/api/shifts öffnen. Es erscheinen die drei offenen Schichten als JSON.
2. http://127.0.0.1:5000/api/shifts?district=Neukölln öffnen. Es bleibt nur „Barhilfe Konzertabend“.
3. http://127.0.0.1:5000/api/shifts?min_wage=x öffnen. Die Antwort hat Status 400 und eine Fehlerliste zum Feld `min_wage`.
4. http://127.0.0.1:5000/api/bookings öffnen. Ohne Anmeldung antwortet die API mit Status 401 und `{"error": "Nicht angemeldet"}`.
5. Als sara@beispiel.de anmelden und http://127.0.0.1:5000/api/bookings noch einmal öffnen. Dort stehen „Service-Aushilfe Brunch“ und „Küchenhilfe Mittag“, beide mit dem Status `confirmed`.

## Activities

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell für Buchungen, eine Anfrage pro Person und Schicht (`Booking`) | [dec0f9a](https://github.com/tommy67d/OneShift/commit/dec0f9a) | [FSWD-Kurs: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Freie Plätze und Status einer Schicht berechnen (`free_spots()`, `get_status()`) | [ee7bdb0](https://github.com/tommy67d/OneShift/commit/ee7bdb0) | [FSWD-Kurs: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Statustexte für Buchungen auf Deutsch und Englisch | [e2852e5](https://github.com/tommy67d/OneShift/commit/e2852e5) | [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Anfragen ansehen, bestätigen und ablehnen (`GET /company/shifts/<id>/requests`, `POST /company/bookings/<id>/confirm`, `.../reject`) | [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| REST-API mit Filtern und Fehlerantworten (`GET /api/shifts`, `GET /api/bookings`) | [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) | [FSWD-Kurs: REST API Design](https://hwrberlin.github.io/fswd/api.html), [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) |

## Portfolio Ownership

Ich hatte Portfolio **A** in unserem Team mit **4 Personen**.

| Portfolio Task | Concrete Tasks at OneShift | Proof |
| :-- | :-- | :-- |
| **Discovery Process** | | |
| Coordinate data constraints | [offen] |  |
| Review schema changes | [offen] |  |
| Verify database readiness | [offen] |  |
| **API** | | |
| Define the API purpose | Zwei Operationen für Maschinen: offene Schichten für andere Jobportale oder Apps (`GET /api/shifts`) und die eigenen Buchungen für einen Kalender (`GET /api/bookings`). | [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) |
| Integrate API behavior | Beide Operationen antworten mit JSON, benutzen dieselben Filter wie der Feed und geben Fehler einheitlich zurück (400 bei falschem Filter, 401 ohne Anmeldung). | [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) |
| Verify API readiness | Tests für beide Operationen mit Erfolgs- und Fehlerfällen. | [b490116](https://github.com/tommy67d/OneShift/commit/b490116) |
| Beispieldaten (`flask seed-db`) und Tests für alle Features | [b490116](https://github.com/tommy67d/OneShift/commit/b490116) |

# AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | Claude | Hilfe beim Buchungsmodell | `db.py` (Booking), `templates/shift_requests.html` | Asked how to model the relation between students, shifts and bookings. I designed and wrote the model myself.<br><br>**Prompt:** brauche eine booking tabelle in flask-sqlalchemy (student fragt schicht an, status: angefragt/bestätigt/abgelehnt). wie verhindere ich doppelte anfragen auf dieselbe schicht, reicht das im code zu prüfen oder lieber in der db? |
| 02 | Claude | Hilfe bei der REST-API | `app.py` (API) | Asked how to return database objects as JSON in Flask. I implemented the endpoints myself.<br><br>**Prompt:** wie gebe ich sqlalchemy objekte als json zurück in flask |
| 03 | Claude | Hilfe bei den Tests | `db.py` (Beispieldaten), `test_shifts.py` | Asked how to test Flask routes with a separate test database. I wrote the test cases myself.<br><br>**Prompt:** ich will unittest tests für unsere flask app schreiben. problem: die sollen nicht unsere echte sqlite datei benutzen, geht das mit einer in-memory db? und meine POST tests schlagen fehl wegen csrf token, muss ich das im test ausschalten oder gibts nen besseren weg |

## Design Decisions that I led

- [07](../design-decisions/dd-07.md)
- [08](../design-decisions/dd-08.md)