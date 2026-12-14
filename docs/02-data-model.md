[← Documentation Home](README.md)

# Data Model

## Overview

OneShift speichert Konten, ausgeschriebene Schichten, Schicht-Vorlagen und Buchungen. Beide Nutzergruppen stehen in der Tabelle `User` und werden über die Spalte `role` unterschieden: `company` für Gastronomie- und Eventbetriebe, `student` für Studierende.

Betriebe bieten mit einer `Shift` einen einzelnen Einsatz an. Studierende fragen ihn an, dadurch entsteht eine `Booking`. Sie verbindet Angebot und Nachfrage.

## Entity-Relationship Diagram

```mermaid
erDiagram
    direction TB

    User ||--o{ Shift : publishes
    User ||--o{ ShiftTemplate : saves
    User ||--o{ Booking : requests
    Shift ||--o{ Booking : receives

    User {
        int id PK
        string email UK
        string password_hash
        string role
        string name
        string phone
        string lang
        date enrolled_until
        json languages
        text about
        string street
        string postal_code
        string district
        string industry
        string contact_person
        string default_district
        decimal default_wage
    }

    ShiftTemplate {
        int id PK
        int company_id FK
        string title
        string activity
        string district
        string language
        text description
        time start_time
        time end_time
        decimal hourly_wage
        int positions
    }

    Shift {
        int id PK
        int company_id FK
        string title
        string activity
        string district
        string language
        text description
        datetime start
        datetime end
        decimal hourly_wage
        int positions
        boolean cancelled
    }

    Booking {
        int id PK
        int shift_id FK
        int student_id FK
        string status
        decimal hours_worked
        decimal tip
        int rating_of_student
        text comment_of_student
        int rating_of_company
        text comment_of_company
    }
```

## Entities and Relationships

### User

Ein Konto gehört immer zu genau einer Rolle. Einige Spalten gelten nur für eine der beiden Rollen und bleiben bei der anderen leer:

- nur Studierende: `enrolled_until`, `languages`, `about`
- nur Unternehmen: `street`, `postal_code`, `district`, `industry`, `contact_person`, `default_district`, `default_wage`

`enrolled_until` ist das Ende der Immatrikulation. Wer am Tag der Schicht nicht mehr immatrikuliert ist, kann sie nicht anfragen. `languages` speichert Sprache und Niveau zusammen als JSON, zum Beispiel `{"Deutsch": "Gut"}`. Das Passwort wird nur als Hash gespeichert.

Dass nur Unternehmen Schichten anlegen und nur Studierende buchen, prüft die App über die Rolle. Die Datenbank selbst prüft das nicht, denn beide Fremdschlüssel zeigen auf dieselbe Tabelle.

### Shift

Eine Schicht ist ein Einsatz mit Beginn, Ende, Lohn und Anzahl der gesuchten Personen. `start` und `end` enthalten Datum und Uhrzeit. Deshalb kann eine Schicht auch über Mitternacht gehen.

Ob eine Schicht offen, besetzt oder vergangen ist, steht nicht in der Datenbank. `get_status()` berechnet es aus der aktuellen Zeit, der Anzahl der bestätigten Buchungen und `cancelled`. Als vergangen gilt eine Schicht, sobald sie begonnen hat oder abgesagt wurde. So kann der angezeigte Status nicht von den Buchungen abweichen. Eine abgesagte Schicht wird nicht gelöscht, sondern mit `cancelled` markiert. Ihre Buchungen bleiben erhalten.

### ShiftTemplate

Eine Vorlage enthält dieselben Angaben wie eine Schicht, aber nur Uhrzeiten und kein Datum. Beim Ausschreiben werden ihre Werte in das Formular übernommen, und daraus entsteht eine eigene Schicht. Zwischen Vorlage und Schicht gibt es keinen Fremdschlüssel: Wird eine Vorlage geändert oder gelöscht, bleiben bereits ausgeschriebene Schichten gleich.

### Booking

Eine Buchung gehört zu genau einer Schicht und einer Studentin oder einem Studenten. Dadurch können Studierende viele Schichten anfragen und eine Schicht mehrere Personen haben.

- `status` speichert nur `requested`, `confirmed` oder `rejected`. „Abgeschlossen“, „Abgelaufen“ und „Abgesagt“ werden aus der Zeit und der Schicht berechnet.
- Eine `UniqueConstraint` auf `shift_id` und `student_id` verhindert in der Datenbank, dass jemand dieselbe Schicht zweimal anfragt.
- Studierende können eine angefragte oder bestätigte Buchung bis 24 Stunden vor Beginn stornieren. Sie wird dann gelöscht, und eine neue Anfrage ist möglich. Lehnt der Betrieb ab, bleibt die Buchung mit `rejected` erhalten. Eine zweite Anfrage für diese Schicht ist dann nicht möglich.
- Bestätigte Stunden, Trinkgeld und beide Bewertungen stehen hier, weil sie zu genau einem Einsatz einer Person gehören. Pro Buchung kann jede Seite einmal bewerten.

Der Verdienst wird nicht gespeichert. Er ergibt sich aus `hours_worked`, dem Stundenlohn der Schicht und `tip`.

## Related Design Decisions
