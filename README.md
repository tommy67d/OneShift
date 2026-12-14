# OneShift

Die Plattform, auf der Gastronomie und Eventbetriebe kurzfristig studentische Aushilfen finden, und Studierende flexibel Schichten buchen, die zu ihrem Stundenplan passen.

## Voraussetzungen

- Windows oder macOS
- Git
- Python 3 (entwickelt und getestet mit Python 3.14 unter Windows)

## Installation und Start

### Windows (PowerShell)

```powershell
git clone https://github.com/tommy67d/OneShift.git
cd OneShift
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m flask run
```

### macOS (Terminal)

```bash
git clone https://github.com/tommy67d/OneShift.git
cd OneShift
python3 -m venv venv
./venv/bin/python -m pip install -r requirements.txt
./venv/bin/python -m flask run
```

Danach im Browser http://127.0.0.1:5000 öffnen. Beenden mit `Strg` + `C` (macOS: `ctrl` + `C`).

Ist der Port 5000 belegt, den letzten Befehl mit `--port 5001` ergänzen und http://127.0.0.1:5001 öffnen.

## Beispielkonten

Die Datenbank mit Beispieldaten liegt schon in `instance/oneshift.sqlite`. Alle Konten haben das Passwort `oneshift-test`.

| Rolle | Name | E-Mail |
|---|---|---|
| Unternehmen | Café Lindenblatt | cafe@beispiel.de |
| Unternehmen | Kulturbar Ost | bar@beispiel.de |
| Studierende | Lena M. | lena@beispiel.de |
| Studierende | Sara A. | sara@beispiel.de |

## Happy Path

Ein Betrieb stellt eine Schicht ein, eine Studentin fragt sie an, und der Betrieb bestätigt sie.

1. Auf „Anmelden“ klicken und als Café Lindenblatt anmelden. Es öffnet sich „Meine Schichten“.
2. Auf „Schicht erstellen“ klicken und eintragen: Titel „Aushilfe Sommerfest“, Tätigkeit „Service“, von 12:00 bis 18:00, Ort „Kreuzberg“, Stundenlohn 16, 1 Person, Sprache „Deutsch oder Englisch“, Datum 07.08.2027.
3. Auf „Speichern“ klicken. Es erscheint „Schicht veröffentlicht.“
4. Auf „Abmelden“ klicken und als Lena M. anmelden. Es öffnet sich „Offene Schichten“.
5. Bei „Datum“ den 07.08.2027 wählen und auf „Filter anwenden“ klicken. Es bleibt eine Schicht übrig.
6. Auf „Details“ und dann auf „Schicht anfragen“ klicken. In „Meine Schichten“ steht die Schicht als „Angefragt“.
7. Abmelden und wieder als Café Lindenblatt anmelden. Bei „Aushilfe Sommerfest“ auf „Anfragen und Stunden“ und dann auf „Bestätigen“ klicken. Es erscheint „Anfrage bestätigt.“
8. Auf „Meine Schichten“ und dann auf „Besetzt“ klicken. Die Schicht steht dort mit „1 von 1 besetzt“.
9. Wieder als Lena M. anmelden. In „Meine Schichten“ steht die Schicht jetzt als „Bestätigt“.

## Beispieldaten neu anlegen

Die Beispielschichten liegen wenige Tage nach dem Anlegen der Datenbank. Sind sie schon vorbei oder sollen alle Änderungen weg, den Server beenden und die Daten neu anlegen. Das löscht alles, was in der App eingetragen wurde.

Windows:

```powershell
.\venv\Scripts\python.exe -m flask init-db
.\venv\Scripts\python.exe -m flask seed-db
```

macOS:

```bash
./venv/bin/python -m flask init-db
./venv/bin/python -m flask seed-db
```

## Dokumentation

Die Projektdokumentation liegt in [docs/README.md](docs/README.md).