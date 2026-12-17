# Testprotokoll · Sprint 1

**Projekt:** Hausaufgaben-Tracker  
**Testgegenstand:** Aufgabe erfassen, anzeigen und den Status ändern  
**Testbasis:** Akzeptanzkriterien in [Backlog.md](Backlog.md)

## Ergebnisse des lokalen HTTP-Tests

| Test | Prüfung | Beobachtung | Ergebnis |
| --- | --- | --- | --- |
| T01 | Startseite mit leerer SQLite-Datenbank abrufen | Die Übersicht zeigt „Noch keine Aufgaben.“ | Bestanden |
| T02 | Titel aus Leerzeichen oder ungültiges Kalenderdatum absenden | Der Server liefert HTTP 400. Die Übersicht bleibt leer. | Bestanden |
| T03 | Gültige Aufgabe erfassen | Titel und Abgabetermin erscheinen in der Übersicht. Die Aufgabe ist offen. | Bestanden |
| T04 | Zwei Aufgaben mit unterschiedlichen Terminen erfassen | Offene Aufgaben werden nach Termin sortiert. Erledigte folgen danach. | Bestanden |
| T05 | Eine Aufgabe erledigen und den Server neu starten | Beide Aufgaben sind weiterhin vorhanden. Die erledigte Aufgabe behält ihren Status. | Bestanden |
| T06 | Die erledigte Aufgabe wieder öffnen | In der Übersicht wird sie wieder als offen angezeigt. | Bestanden |

Getestet wurde über HTTP mit einer temporären SQLite-Datenbank. Im Windows-Browser wurde der Start der Anwendung anhand der sichtbaren Startseite bestätigt.

## Demo im Unterricht

- [ ] „Mathe – Binomialverteilung üben“ mit einem Abgabetermin speichern.
- [ ] Den Eintrag in der Übersicht zeigen und auf „Erledigen“ klicken.
- [ ] Die Seite neu laden und den gespeicherten Status zeigen.
