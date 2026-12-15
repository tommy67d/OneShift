# OneShift – Nisar: Lokale Einrichtung und Design Decisions

Diese Anleitung beschreibt die lokale Einrichtung, die beiden Design-Decision-Branches und die Dokumentation. Vor dem Commit die Tests gegen den aktuellen App-Stand ausführen und die Commit-Links überprüfen. Die Skripte brechen bei unerwarteten Quelltextstellen ab.

## 1. Ausgangsstand sichern

In PowerShell in deinem OneShift-Ordner:

```powershell
git status --short
git branch --show-current
```

Falls Änderungen vorhanden sind: zuerst prüfen, gezielt committen und auf dem eigenen Branch pushen. Nicht blind `git add .` benutzen. Erst bei sauberem Arbeitsbaum fortfahren:

```powershell
git switch main
git fetch origin
git reset --hard origin/main
git status --short
git log -1 --oneline
```

Kein `git pull` auf dem alten main. Das Reset überschreibt abweichende lokale main-Commits; vorher sichern, wenn dort eigene Arbeit liegt. Falls die Branches unten bereits existieren, nicht überschreiben, sondern deren Stand zuerst prüfen. Das ZIP außerhalb des Repositorys entpacken; `$P` entsprechend setzen. Beispiel:

```powershell
$P = "$HOME\Downloads\oneshift-nisar"
$py = ".\venv\Scripts\python.exe"
```

Falls deine virtuelle Umgebung `.venv` statt `venv` heißt, Pfad anpassen. Abhängigkeiten laut aktueller Repo-README installieren.

## 2. DD-07: gespeicherter Status

```powershell
git switch --no-track -c dd.07-status-speichern origin/main
& $py "$P\experiment.py" apply 07
git diff -- app.py db.py
& $py "$P\experiment.py" test 07
```

Nur wenn alle Tests erfolgreich sind, fortfahren. Das Skript testet mit einer neuen In-Memory-Datenbank. Es vergleicht gespeicherten und berechneten Status nach einer Bestätigung, einer Stornierung und bei vergangener bzw. als abgesagt markierter Schicht. Es verwendet keine reale DB und ändert `get_status()` nicht; beide Varianten bleiben direkt vergleichbar. Die Absage wird für den Vergleich auf Modellebene gesetzt, nicht als UI-Test. Der gespeicherte Wert wird nur beim Stornieren einer bestätigten Buchung auf `open` gesetzt, damit eine bloße Anfrage keinen Platz freigibt.

```powershell
git add app.py db.py
git commit -m "test persisted shift status"
git push -u origin dd.07-status-speichern
```

Branch behalten, NICHT mergen.

## 3. DD-08: API-Token

```powershell
git fetch origin
git switch --no-track -c dd.08-api-token origin/main
& $py "$P\experiment.py" apply 08
git diff -- app.py db.py
& $py "$P\experiment.py" test 08
```

Der Test prüft fehlenden/falschen Token, gültigen Studierenden-Token, getrennte Buchungen, Unternehmen, Session ohne Token und öffentliche Schichten. Test-Tokens werden zufällig nur in der In-Memory-DB erzeugt und nicht committet. Das ist ein Prototyp, kein vollständiges produktives Token-System (Ausgabe, Hashing, Ablauf und Sperrung fehlen). Die Rollenprüfung bleibt ausdrücklich erhalten. Nur wenn die Tests erfolgreich sind:

```powershell
git add app.py db.py
git commit -m "test bearer token authentication for bookings API"
git push -u origin dd.08-api-token
```

Branch behalten, NICHT mergen.

## 4. Dokumentationsbranch

```powershell
git switch main
git fetch origin
git reset --hard origin/main
git switch --no-track -c nisar/design-decisions origin/main
```

Vor dem Kopieren vorhandene Dateien prüfen (nicht die Arbeit anderer überschreiben). Die zwei DD-Dateien orientieren sich am Format von dd-03. Alte Commit-Links gegen GitHub überprüfen. Nur die eigenen Dateien hinzufügen. Falls `docs/design-decisions/README.md` die zwei Links noch nicht enthält, ergänze dort nur deine Einträge in Absprache mit dem Team.

```powershell
Copy-Item "$P\dd-07.md" docs/design-decisions/dd-07.md
Copy-Item "$P\dd-08.md" docs/design-decisions/dd-08.md
```

Die beiden weiteren Dokumente ergänzen. API-Datei nicht überschreiben, wenn sie schon existiert. Discovery-Review vor dem Commit mit den echten Dateien abgleichen.

```powershell
Copy-Item "$P\api.md" docs/api.md
Copy-Item "$P\nisar-discovery-review.md" docs/product-discovery/nisar-discovery-review.md
```

Contributor: `contributor-abschnitte.md` enthält die Abschnitte Vertical Feature Ownership, Portfolio Ownership und Design Decisions that I led. Diese in `docs/contributors/nisar-ouhammouch.md` an die entsprechenden Stellen einsetzen; deine bestehenden Meta-Goals behalten. Quellen und Verweise überprüfen. Ergänze ggf. Links in docs/README.md in Absprache mit dem Team.

```powershell
git status --short
git diff -- docs
git add docs/design-decisions/dd-07.md docs/design-decisions/dd-08.md
# Nach Prüfung und tatsächlicher Ergänzung separat:
# git add docs/api.md docs/product-discovery/nisar-discovery-review.md docs/contributors/nisar-ouhammouch.md
# ggf. gezielt geänderte README-Dateien hinzufügen
git diff --cached --stat
git commit -m "document shift status and API authentication decisions"
# Weitere echte Dokumentationsänderungen ggf. mit einem separaten thematischen Commit erfassen.
git status --short
```

Vor dem PR auf aktuellem main aufbauen. Voraussetzung: clean working tree.

```powershell
git fetch origin
git switch main
git reset --hard origin/main
git switch nisar/design-decisions
git rebase main
git diff --check main...HEAD
git log --oneline main..HEAD
git push -u origin nisar/design-decisions
```

Bei Konflikten nicht blind übernehmen: `git status`, betroffene Dateien prüfen und ggf. `git rebase --abort`. Wurde der eigene Branch zuvor bereits gepusht und durch das Rebase geändert, erst Remote-Stand prüfen; niemals Force-Push auf main. PR nur für den Dokumentationsbranch öffnen, Änderungen überprüfen und nach Teamreview mergen. Beide Versuchszweige bleiben separat.
