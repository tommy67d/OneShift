[← Contributors](README.md)

# Malik Madarati , Matrikelnr.: 77209110262

## Meta-Goals


### Target grade

2,0

### Personal goals
Ich möchte verstehen, wie Authentifizierung und Sessions in Flask sicher umgesetzt werden.
Ich möchte lernen, echte Nutzerinterviews zu führen und daraus Anforderungen abzuleiten.

### Eidesstattliche Erklärung
## [Malik Madarati, Matrikelnr.: 77209110262]

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
Die nicht vollständige Offenlegung genutzter KI-Systeme;
Jegliche Nutzung von Agentic AI.
Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

### Vertical features

#### Registrierung, Login & Rollen
Registrierung als Student oder Unternehmen
Anmelden und Abmelden mit sicherem Passwort
Jede Rolle kann nur auf ihre eigenen Bereiche zugreifen
Profilseite für Studierende (Studierendenstatus mit Ablaufdatum, Sprachkenntnisse) und Unternehmen (Firmenname, Adresse, Branche, Standartwerte für Ort und Stundenlohn)  
Sprachumschalter Deutsch/ Englisch, gespeicherte Sprache im Profil


## Vertical Feature Ownership

Ich war verantwortlich für das Feature **Registrierung, Login, Rollen und Sprache** in OneShift.

Studierende und Unternehmen registrieren sich mit ihrer Rolle, melden sich an und pflegen ihr Profil. Jede Rolle kommt nur auf ihre eigenen Seiten, fremde Seiten werden mit Fehler 403 abgelehnt. Die Oberfläche gibt es auf Deutsch und Englisch, die gewählte Sprache wird im Konto gespeichert.

Passwörter werden nur als Hash gespeichert und müssen mindestens 8 Zeichen haben. Jede E-Mail-Adresse kann nur einmal registriert werden.

### Step-by-step walkthrough

**Vorbereitung**

1. Die App wie in der [README](../../README.md) starten und http://127.0.0.1:5000 öffnen.
2. Niemand ist angemeldet.

**1. Konto erstellen**

1. Im Menü auf „Anmelden“ und dann auf „Konto erstellen“ klicken.
2. Bei „Ich bin“ „Studierende/r“ wählen, Name „Test Person“, E-Mail „test@beispiel.de“ und ein Passwort mit mindestens 8 Zeichen eintragen. Auf „Registrieren“ klicken. Das Profil öffnet sich mit „Willkommen! Bitte vervollständige dein Profil.“
3. „Immatrikuliert bis“ und bei „Deutsch“ und „Englisch“ ein Niveau eintragen, dann auf „Speichern“ klicken. Es erscheint „Profil gespeichert.“

**2. Sprache wechseln**

1. Im Menü auf „EN“ klicken. Das Menü heißt jetzt „Find shifts“, „My shifts“, „Earnings“ und „Profile“.
2. Mit „DE“ zurückwechseln.

**3. Rollen und Anmeldung**

1. In der Adresszeile http://127.0.0.1:5000/company/shifts öffnen. Der Zugriff wird mit Fehler 403 abgelehnt, weil die Seite nur für Unternehmen ist.
2. Zurückgehen, auf „Abmelden“ klicken und sich mit test@beispiel.de wieder anmelden. Es öffnet sich „Offene Schichten“.
3. Abmelden und mit lena@beispiel.de und einem falschen Passwort anmelden. Es erscheint „E-Mail oder Passwort ist falsch.“
4. Unter „Konto erstellen“ lena@beispiel.de noch einmal registrieren. Es erscheint „Diese E-Mail ist bereits registriert.“

Der Code zu diesen Commits stammt größtenteils aus Anleitungen von Claude, siehe AI Directory.

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Registrierung, Login und Logout (`GET`, `POST /register`, `/login`, `POST /logout`) | [33c1a13](https://github.com/tommy67d/OneShift/commit/33c1a13) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) |
| Rollenprüfung für alle Seiten (`login_required`, `student_required`, `company_required`) | [33c1a13](https://github.com/tommy67d/OneShift/commit/33c1a13) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Profile für Studierende und Unternehmen (`GET`, `POST /profile`) | [33c1a13](https://github.com/tommy67d/OneShift/commit/33c1a13) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [FSWD-Kurs: User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) |
| Sprachumschalter, Sprache im Konto speichern (`POST /lang/<lang>`) | [33c1a13](https://github.com/tommy67d/OneShift/commit/33c1a13) | [FSWD-Kurs: Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) |
| Versuch: Studierende und Unternehmen in zwei Tabellen (Design Decision 05) | [dd.05-zwei-tabellen](https://github.com/tommy67d/OneShift/tree/dd.05-zwei-tabellen), [1bc34d3](https://github.com/tommy67d/OneShift/commit/1bc34d3) | [FSWD-Kurs: Design Decisions](https://hwrberlin.github.io/fswd/design-decisions.html) |
```

*Portfolio*

```markdown
##Portfolio Ownership

Ich hatte Portfolio D in unserem Team mit 4 Personen**.

| Portfolio Task | Concrete Tasks at OneShift | Proof |
| :-- | :-- | :-- |
| **Product Rules** | | |
| Identify shared product rules | [offen] |  |
| Integrate domain behavior | [offen] |  |
| Align HTML and API behavior | [offen] |  |
| **Documentation Quality** | | |
| Maintain documentation structure | [offen] |  |
| Coordinate documentation quality | [offen] |  |
| Review design decisions | [offen] |  |
| Verify contribution documentation | [offen] |  |
| **Repository Delivery** | | |
| Coordinate release identification | [offen] |  |
| Verify readme instructions | [offen] |  |

### Weitere Beiträge

| Beitrag | Proof |
| :-- | :-- |
| Rollen und Login, die alle Features benutzen | [33c1a13](https://github.com/tommy67d/OneShift/commit/33c1a13) |
| Design Decisions 05 und 06 vorbereitet | [dd.05-zwei-tabellen](https://github.com/tommy67d/OneShift/tree/dd.05-zwei-tabellen), [97102e1](https://github.com/tommy67d/OneShift/commit/97102e1) |

*AI directory*
## Malik Madarati

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | Claude | Hilfe bei Login und Rollen | `app.py` (Login, Registrierung), `templates/login.html` | Asked how to store passwords securely and restrict pages by role. I implemented login and the role checks myself.<br><br>**Prompt:** Hallo, ich soll Login und Registrierung machen. Wir haben 2 Rollen (Student und Unternehmen), ohne Flask-Login nur mit session. Wie speicher ich passwörter sicher und wie kann ich seiten nur für eine rolle freigeben? hab was von decorators gehört aber verstehe das nicht ganz |
| 02 | Claude | Hilfe beim Sprachumschalter | `app.py` (Profil, Sprache), `templates/profile.html` | Asked how to switch the UI language and remember it. I built the switcher and the profile pages myself.<br><br>**Prompt:** sprache de/en soll nach logout und wieder login gleich bleiben, wo speicher ich das am besten? |

## Design Decision 
- [05](../design-decisions/dd-05.md)
- [06](../design-decisions/dd-06.md)