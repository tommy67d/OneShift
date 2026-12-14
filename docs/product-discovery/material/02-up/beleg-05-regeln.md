# Beleg 05: Regeln für Studierende

- Art: öffentliche Quellen

- Quelle 1: [Deutsche Rentenversicherung, Werkstudentenprivileg](https://www.deutsche-rentenversicherung.de/DRV/DE/Experten/Arbeitgeber-und-Steuerberater/summa-summarum/Lexikon/W/werkstudentenprivileg)

- Quelle 2: [Fünfte Mindestlohnanpassungsverordnung](https://www.gesetze-im-internet.de/milov5/BJNR10C0A0025)

## Was man sieht

- Wer studiert und in der Regel höchstens 20 Stunden pro Woche arbeitet, ist in der Kranken-, Pflege- und Arbeitslosenversicherung versicherungsfrei.
- Der Mindestlohn beträgt 13,90 € ab dem 01.01.2026 und 14,60 € ab dem 01.01.2027.

## Unsere Deutung

Der Betrieb muss wissen, ob jemand eingeschrieben ist. Deshalb fragt OneShift „Immatrikuliert bis“ ab und prüft es am Tag der Schicht. Beide Mindestlohn-Werte stehen in `forms.py` und hängen vom Datum der Schicht ab. Die 20-Stunden-Grenze prüft OneShift nicht.
