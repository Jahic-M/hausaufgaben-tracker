# GitHub vor dem Review einrichten

1. **Repo vorbereiten.** Lege ein leeres Repo namens `hausaufgaben-tracker` an. Öffne den entpackten Projektordner im VS-Code-Terminal. Erzeuge darin den ersten Commit und verwende die von GitHub angezeigte Remote-URL.

   ```powershell
   git init -b main
   git add .
   git commit -m "Hausaufgaben-Tracker mit Sprint-Review-Unterlagen"
   git remote add origin DEINE_REPO_URL
   git push -u origin main
   ```

2. **Issues anlegen.** Übernimm aus [Backlog.md](Backlog.md) die vier Story-Titel und jeweils Formulierung sowie Akzeptanzkriterien. Lege unter **Issues → Labels** die Labels `user-story`, `technik`, `SP: 2` und `SP: 3` an. Gib jeder Story `user-story` und das passende SP-Label. Wähle dich unter **Assignees** aus.
3. **Sub-Issues anlegen.** Öffne „Aufgabe erfassen“ und erstelle dort über **Create sub-issue** die beiden beschriebenen Technik-Issues. Schreibe in beide Beschreibungen zusätzlich `Teil von #NUMMER` mit der tatsächlichen Nummer der Hauptstory, z. B. `Teil von #1`, falls diese Nummer stimmt. Setze das Label `technik` und trage dich als Assignee ein.
4. **Project befüllen.** Erstelle ein GitHub Project „Hausaufgaben-Tracker“ mit Board-Layout. Füge alle vier echten Story-Issues und beide Technik-Issues zum Project hinzu. Verwende neben dem Board eine ungefilterte Tabellenansicht **Product Backlog** mit Titel, Status, Assignees, Labels und Sprint. So ist das gesamte Backlog auf einen Blick sichtbar.
5. **Sprint eintragen.** Lege im Project ein Feld `Sprint` vom Typ **Iteration** an. Trage Sprint 1 und Sprint 2 mit Datum ein. Die Beispielzeiträume stehen im Projektauftrag. Passe sie bei Bedarf an den Unterrichtstermin an. Weise den drei aktuellen Stories und den beiden Technik-Issues Sprint 1 zu. Weise der Filter-Story Sprint 2 zu. Blende das Sprint-Feld in der Tabellenansicht ein.
6. **Status pflegen.** Verwende **To Do**, **In Progress** und **Done** als Board-Spalten. Nach Abnahme schließt du die drei umgesetzten Stories und die erledigten Technik-Issues und prüfst, dass sie in **Done** liegen. Die Filter-Story bleibt offen in **To Do**. Ist gerade keine Aufgabe aktiv, bleibt **In Progress** leer.
7. **Sichtbarkeit prüfen.** Öffne vor dem Review Repo, Project und App in drei Tabs. Prüfe, dass die Lehrkraft bei Bedarf Zugriff auf Repo und Project hat.
