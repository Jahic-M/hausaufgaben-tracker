# Architektur und Diagramme

Der Browser zeigt serverseitig erzeugtes HTML. Der HTTP-Handler validiert die Formulardaten und speichert sie in SQLite. Nach dem Speichern oder einer Statusänderung lädt der Browser die Übersicht per Weiterleitung neu.

## ER-Diagramm

Die Anwendung hat eine Entität. Jede Aufgabe speichert ihren Status als 0 (offen) oder 1 (erledigt).

```mermaid
erDiagram
    AUFGABE {
        INTEGER id PK
        TEXT titel
        TEXT faellig_am
        INTEGER erledigt
    }
```

## UML-Sequenzdiagramm · Aufgabe speichern

```mermaid
sequenceDiagram
    actor Schueler as Schüler:in
    participant Browser
    participant Handler as TrackerHandler
    participant SQLite
    Schueler->>Browser: Titel und Abgabetermin eingeben
    Browser->>Handler: POST /aufgaben
    alt Eingabe gültig
        Handler->>SQLite: Aufgabe als offen speichern
        SQLite-->>Handler: Transaktion abgeschlossen
        Handler-->>Browser: 303 zur Übersicht
        Browser->>Handler: GET /
        Handler->>SQLite: Aufgaben sortiert lesen
        SQLite-->>Handler: Aufgabenliste
        Handler-->>Browser: 200 Übersicht anzeigen
    else Eingabe ungültig
        Handler-->>Browser: 400 mit Fehlermeldung
    end
```
