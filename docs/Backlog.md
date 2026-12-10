# Product Backlog

| Issue-Titel | Iteration | Status nach Demo-Abnahme | Story Points |
| --- | --- | --- | --- |
| Aufgabe erfassen | Sprint 1 | Done | 3 |
| Aufgabenübersicht anzeigen | Sprint 1 | Done | 2 |
| Aufgabenstatus ändern | Sprint 1 | Done | 2 |
| Aufgaben nach Status filtern | Sprint 2 | To Do | 2 |

Verantwortlich für alle Stories und technischen Unteraufgaben ist Muhamed Jahic. Auf GitHub wird sein tatsächlicher Benutzername als Assignee ausgewählt. Referenz für 2 SP ist „Aufgabenübersicht anzeigen“. Das Speichern mit Validierung und Datenbankzugriff wird mit 3 SP geschätzt. Sprint 1 umfasst 7 SP, Sprint 2 umfasst 2 SP.

### Aufgabe erfassen · 3 SP

Als Schüler:in möchte ich eine Aufgabe mit Titel und Abgabetermin erfassen, um meine Abgaben festzuhalten.

- [ ] Ein Titel mit 1–100 Zeichen nach Entfernen äußerer Leerzeichen und ein gültiges Datum werden akzeptiert.
- [ ] Bei fehlender oder ungültiger Eingabe wird keine Aufgabe gespeichert.
- [ ] Die neue Aufgabe erscheint als „Offen“ und bleibt nach einem Neustart vorhanden.

Technische Sub-Issues (jeweils nach Erstellung der Hauptstory anlegen und im Beschreibungstext auf deren echte GitHub-Nummer verweisen):

1. **Eingabeformular und Validierung umsetzen** · Formularfelder für Titel und Termin einbauen und Pflichtdaten serverseitig prüfen.
2. **SQLite-Speicherung der Aufgabe umsetzen** · Tabelle beim Start anlegen und geprüfte Eingaben mit Anfangsstatus „Offen“ speichern.

### Aufgabenübersicht anzeigen · 2 SP

Als Schüler:in möchte ich Titel, Abgabetermin und Status meiner Aufgaben sehen, um meine nächsten Abgaben zu erkennen.

- [ ] Bei leerer Liste steht „Noch keine Aufgaben“.
- [ ] Jede gespeicherte Aufgabe zeigt Titel, Termin im Format TT.MM.JJJJ und Status.
- [ ] Offene Aufgaben stehen vor erledigten. Innerhalb jedes Status stehen frühere Termine zuerst.

### Aufgabenstatus ändern · 2 SP

Als Schüler:in möchte ich eine Aufgabe erledigen und wieder öffnen können, um meinen tatsächlichen Fortschritt festzuhalten.

- [ ] „Erledigen“ wechselt den Status der gewählten Aufgabe auf „Erledigt“.
- [ ] „Wieder öffnen“ wechselt den Status zurück auf „Offen“.
- [ ] Der Status bleibt nach Neuladen und Neustart erhalten.

### Aufgaben nach Status filtern · 2 SP

Als Schüler:in möchte ich zwischen allen, offenen und erledigten Aufgaben filtern, um mich auf die nächsten Abgaben zu konzentrieren.

- [ ] Standardmäßig zeigt die Übersicht alle Aufgaben.
- [ ] „Offen“ zeigt nur offene Einträge und „Erledigt“ zeigt nur erledigte Einträge.
- [ ] Die Filterauswahl verändert keine gespeicherten Aufgaben.
