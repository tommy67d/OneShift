[← Documentation Home](README.md)

# REST-API

OneShift stellt zwei lesende GET-Endpunkte bereit. Sie liefern JSON für andere Programme. Die Schichten verwenden dieselben Filter und Regeln wie der Feed. Die eigenen Buchungen sind in der bestehenden Implementierung über die Session der Webseite geschützt.

| Endpoint | Zugriff | Antwort |
| --- | --- | --- |
| `GET /api/shifts` | öffentlich | Liste offener Schichten |
| `GET /api/bookings` | angemeldete Studierende | Liste eigener Buchungen mit Status und Schicht |

## Schichten

Beispiele für lokale Aufrufe:

```powershell
curl.exe http://127.0.0.1:5000/api/shifts
curl.exe "http://127.0.0.1:5000/api/shifts?district=Neuk%C3%B6lln"
curl.exe "http://127.0.0.1:5000/api/shifts?min_wage=15"
```

Filter: `date`, `district`, `activity`, `min_wage`, `language`. Ein ungültiger Filter ergibt HTTP 400 mit einem `errors`-Objekt. Eine Suche ohne Treffer ergibt eine leere Liste.

Felder: `id`, `title`, `company`, `activity`, `district`, `language`, `description`, `start`, `end`, `hourly_wage`, `positions`, `free_spots`. Beginn und Ende sind ISO-formatierte Zeitangaben; der Stundenlohn ist eine Zahl.

## Eigene Buchungen

Als Student oder Studentin im Browser anmelden und `http://127.0.0.1:5000/api/bookings` öffnen. Das Login-Cookie wird vom Browser mitgesendet. Die Antwort enthält je Buchung `id`, `status` und `shift` (Schichtobjekt wie oben).

Ohne Anmeldung ergibt der Endpunkt HTTP 401 mit `{"error": "Nicht angemeldet"}`; bei Anmeldung als Unternehmen ist der Zugriff durch die Rollenprüfung mit HTTP 403 gesperrt.

## Prüfung

Grundlage: Repository-Code. Das Token-Experiment gehört ausschließlich auf den separaten DD-08-Testbranch.
