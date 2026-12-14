[← Product Discovery](README.md)

[← Product Discovery](README.md)

# Tests

Wir haben OneShift mit 4 Personen getestet, die die App vorher nicht kannten. Jede Person hat dieselben fünf Aufgaben bekommen: drei als Studentin, zwei als Café.

Unser Ziel war, dass ein Betrieb eine Schicht in unter einer Minute ausschreibt. Gemessen haben wir 52 Sek., 64 Sek., 44 Sek. und 49 Sek. (Durchschnitt: 52,3 Sek. – drei von vier Tests lagen unter einer Minute).

Problem im Test | Was wir gemacht haben | Commit oder Grund

Vorlagen werden im Formular übersehen, weil sie nur unter „Vorlagen“ → „Ausschreiben“ liegen (führte in Test 02 zu 64 Sek.) | Hinweis bzw. Direktlink zu den Vorlagen im Ausschreibungs-Formular ergänzt (oder bewusst so belassen, da nach dem ersten Mal klar) | offener Punkt / ggf. Commit ergänzen

Bei Vorlagen mit einer Person steht grammatikalisch falsch „1 Personen“ | Singular/Plural-Anzeige im Template korrigiert („1 Person“ vs. „X Personen“) | offener Punkt / ggf. Commit ergänzen

Ungültige Eingabe im Lohn-Filter zeigt englische Fehlermeldung („Not a valid decimal value.“) trotz deutscher Sprache | Fehlermeldung im Formular auf Deutsch übersetzt | offener Punkt / ggf. Commit ergänzen

„Verdienst“ wurde von zwei Personen zunächst im Profil statt in der Hauptnavigation gesucht | Menüpunkt „Verdienst“ in der Navigation belassen, da er nach kurzem Blick gefunden wurde | bewusst nicht geändert 

## Raw Material

- [Test 01](material/04-te/test-01.md)
- [Test 02](material/04-te/test-02.md)
- [Test 03](material/04-te/test-03.md)
- [Test 04](material/04-te/test-04.md)