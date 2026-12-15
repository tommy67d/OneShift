## Vertical Feature Ownership

Zugeordnetes Feature: **Anfragen verwalten und REST-API** in OneShift.

Unternehmen sehen zu jeder Schicht, wer sie angefragt hat, und bestätigen oder lehnen die Anfrage ab. Sind alle Plätze vergeben, gilt die Schicht als besetzt und verschwindet aus dem Feed. E-Mail und Telefon der Person sieht das Unternehmen erst nach der Bestätigung.

Über eine REST-API lassen sich offene Schichten und die eigenen Buchungen als JSON abrufen. Die API benutzt dieselben Filter und Regeln wie die Webseite.

### Step-by-step walkthrough

Die folgenden Schritte beschreiben einen Beispielablauf.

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

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell für Buchungen, eine Anfrage pro Person und Schicht (`Booking`) | [dec0f9a](https://github.com/tommy67d/OneShift/commit/dec0f9a) | Projektunterlagen (vollständige Quellen separat dokumentiert) |
| Freie Plätze und Status einer Schicht berechnen (`free_spots()`, `get_status()`) | [ee7bdb0](https://github.com/tommy67d/OneShift/commit/ee7bdb0) | Projektunterlagen (vollständige Quellen separat dokumentiert) |
| Statustexte für Buchungen auf Deutsch und Englisch | [e2852e5](https://github.com/tommy67d/OneShift/commit/e2852e5) | Projektunterlagen (vollständige Quellen separat dokumentiert) |
| Anfragen ansehen, bestätigen und ablehnen (`GET /company/shifts/<id>/requests`, `POST /company/bookings/<id>/confirm`, `.../reject`) | [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) | Projektunterlagen (vollständige Quellen separat dokumentiert) |
| REST-API mit Filtern und Fehlerantworten (`GET /api/shifts`, `GET /api/bookings`) | [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) | Projektunterlagen (vollständige Quellen separat dokumentiert) |

## Portfolio Ownership

Portfolio A: Discovery und API (vorgeschlagene Zuordnung).

| Portfolio Task | Concrete Tasks at OneShift | Proof |
| :-- | :-- | :-- |
| Plan discovery activities | Methoden der Nutzerforschung und Usability-Aufgaben prüfen. | [Discovery-Lückenanalyse](../product-discovery/nisar-discovery-review.md) |
| Maintain discovery evidence | Belegstruktur prüfen. | — |
| Identify discovery gaps | Offene Vermutungen und fehlende Beobachtungen benennen. | [Discovery-Lückenanalyse](../product-discovery/nisar-discovery-review.md) |
| Define the API purpose | Offene Schichten als JSON bereitstellen und Studierenden Zugriff auf ihre eigenen Buchungen ermöglichen. | [API-Beschreibung](../api.md), [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) |
| Integrate API behavior | JSON-Ausgaben, Filter und Zugriffskontrolle für beide GET-Endpunkte. | [063b50e](https://github.com/tommy67d/OneShift/commit/063b50e) |
| Verify API readiness | Automatisierte Tests für die API. | [b490116](https://github.com/tommy67d/OneShift/commit/b490116) |

### Weitere Beiträge

| Beitrag | Proof |
| :-- | :-- |
| Beispieldaten und automatisierte Tests | [b490116](https://github.com/tommy67d/OneShift/commit/b490116) |

## Design Decisions that I led

- [07: Status „besetzt“ berechnen oder speichern?](../design-decisions/dd-07.md)
- [08: API über die Session oder mit Token?](../design-decisions/dd-08.md)
