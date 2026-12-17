# Hausaufgaben-Tracker

Eine lokale Web-App für Schüler:innen, die Hausaufgaben mit Abgabetermin erfassen und ihren Status im Blick behalten möchten.

## Start in zwei Schritten

1. Ordner in VS Code öffnen und im Terminal unter Windows `py -3 app.py` ausführen. Alternativ `python app.py` oder unter Linux/macOS `python3 app.py`.
2. Im Browser [http://127.0.0.1:8000](http://127.0.0.1:8000) öffnen.

Voraussetzung ist Python 3.10 oder neuer. SQLite ist in der Python-Standardbibliothek enthalten. Die Datenbank `aufgaben.db` entsteht beim ersten Start. Mit Strg+C beendest du den Server.

## Unterlagen

- [Projektauftrag](docs/Projektauftrag.md)
- [Architektur und Diagramme](docs/Architektur.md)
- [Product Backlog mit kopierfertigen Story-Issues](docs/Backlog.md)
- [GitHub-Einrichtung](docs/GitHub.md)
- [Sprint Review mit Sprechtext und Checkliste](docs/Sprint-Review.md)
# Hausaufgaben-Tracker

Hausaufgaben und Abgabetermine stehen oft an verschiedenen Stellen, etwa in Moodle, in Teams oder in eigenen Notizen. Der Hausaufgaben-Tracker bringt sie in einer Übersicht zusammen. Er richtet sich an Schüler:innen, die schnell sehen möchten, **welche Aufgabe als Nächstes fällig ist und was bereits erledigt wurde**.

## Was die App kann

| Funktion | So funktioniert sie |
| --- | --- |
| Aufgabe erfassen | Einen Titel und einen Abgabetermin eingeben. Die App prüft beide Angaben und speichert die Aufgabe als offen. |
| Abgaben überblicken | Die Übersicht zeigt Titel, Termin und Status. Offene Aufgaben stehen oben. Innerhalb jedes Status werden frühere Termine zuerst angezeigt. |
| Fortschritt festhalten | Eine Aufgabe als erledigt markieren oder sie bei Bedarf wieder öffnen. |
| Daten behalten | Aufgaben und ihr Status bleiben nach dem Schließen des Browsers und nach einem Neustart des Servers erhalten. |

## Sprint-Stand

**Sprint 1 · Umgesetzt.** Eine Hausaufgabe lässt sich vom Erfassen bis zum Erledigen in derselben Anwendung verwalten. Geprüft wurden unter anderem ungültige Eingaben, die Sortierung und der gespeicherte Status nach einem Neustart.

**Sprint 2 · Geplant.** Die Übersicht soll nach Status filterbar werden. Über „Alle“, „Offen“ und „Erledigt“ soll man gezielt auswählen können, welche Aufgaben angezeigt werden.

## Lokal starten

Voraussetzung ist **Python 3.10 oder neuer**. Öffne den Ordner mit `app.py` und starte im Terminal unter Windows:

```powershell
py app.py
```

Unter macOS oder Linux lautet der Befehl `python3 app.py`. Öffne anschließend [den Tracker im Browser](http://127.0.0.1:8000). Mit **Strg+C** beendest du den Server.

## Kurze Demo für den Sprint Review

1. **„Mathe – Binomialverteilung üben“** mit einem Abgabetermin eintragen und speichern.
2. Zeigen, dass Titel und Termin in der Übersicht erscheinen und der Status **„Offen“** lautet.
3. Auf **„Erledigen“** klicken und die Seite neu laden. Die Aufgabe bleibt als **„Erledigt“** gespeichert.

## Technische Umsetzung

`app.py` startet einen lokalen HTTP-Server, verarbeitet die Formulare und erzeugt die HTML-Ansicht. SQLite speichert Titel, Abgabetermin und Status in der beim ersten Start angelegten Datei `aufgaben.db`. Die App verwendet die Python-Standardbibliothek und braucht keine zusätzlichen Pakete.

## Projektdokumentation

- [Projektauftrag](docs/Projektauftrag.md) mit Ziel, Umfang und Abnahme
- [Architektur](docs/Architektur.md) mit ER- und UML-Diagramm
- [Product Backlog](docs/Backlog.md) mit User Stories, Akzeptanzkriterien und Story Points
- [Sprint Review](docs/Sprint-Review.md) mit Demoablauf und Checkliste
- [GitHub-Einrichtung](docs/GitHub.md) für Issues und Sprint-Board
