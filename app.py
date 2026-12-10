from contextlib import contextmanager
from datetime import date
from html import escape
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sqlite3
from urllib.parse import parse_qs, urlsplit

DATABASE = Path(__file__).with_name("aufgaben.db")


@contextmanager
def database():
    connection = sqlite3.connect(DATABASE)
    try:
        with connection:
            yield connection
    finally:
        connection.close()


class TrackerHandler(BaseHTTPRequestHandler):
    def page(self, message="", status=HTTPStatus.OK):
        with database() as connection:
            tasks = connection.execute(
                "SELECT id, titel, faellig_am, erledigt FROM aufgabe "
                "ORDER BY erledigt, faellig_am, id"
            ).fetchall()

        rows = []
        for task_id, title, due, done in tasks:
            action = "Wieder öffnen" if done else "Erledigen"
            label = "Erledigt" if done else "Offen"
            rows.append(
                f'<tr><td>{escape(title)}</td><td>{date.fromisoformat(due):%d.%m.%Y}</td>'
                f'<td>{label}</td><td><form method="post" action="/status">'
                f'<input type="hidden" name="id" value="{task_id}">'
                f'<input type="hidden" name="erledigt" value="{1 - done}">'
                f'<button>{action}</button></form></td></tr>'
            )
        task_rows = "".join(rows) or '<tr><td colspan="4">Noch keine Aufgaben.</td></tr>'
        feedback = f'<p role="alert">{escape(message)}</p>' if message else ""
        html = f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hausaufgaben-Tracker</title>
<style>
body {{margin: 2rem auto; padding: 0 1rem; max-width: 52rem; background: #f3f6fa;
color: #17243b; font: 1rem system-ui, sans-serif}}
section {{background: white; border-radius: .75rem; padding: 1.25rem; margin-bottom: 1rem}}
.new-task {{display: flex; flex-wrap: wrap; gap: .75rem; align-items: end}}
label {{display: grid; gap: .25rem}}
button, input {{font: inherit; padding: .5rem; border-radius: .35rem; border: 1px solid #71819a}}
button {{background: #174f87; color: white; cursor: pointer}}
table {{border-collapse: collapse; width: 100%}}
th, td {{text-align: left; padding: .6rem; border-bottom: 1px solid #dde4ee}}
td:first-child {{overflow-wrap: anywhere}}
.table-wrap {{overflow-x: auto}}
[role=alert] {{color: #992a21}}
</style></head>
<body><main><h1>Hausaufgaben-Tracker</h1>
<section><h2>Neue Aufgabe</h2>{feedback}
<form class="new-task" method="post" action="/aufgaben">
<label>Titel <input name="titel" required maxlength="100"></label>
<label>Abgabetermin <input name="faellig_am" type="date" required></label>
<button>Speichern</button></form></section>
<section class="table-wrap"><h2>Aufgabenübersicht</h2>
<table><thead><tr><th>Titel</th><th>Termin</th><th>Status</th><th>Aktion</th></tr></thead>
<tbody>{task_rows}</tbody></table></section></main></body></html>"""
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if urlsplit(self.path).path == "/":
            self.page()
        else:
            self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self):
        if self.path not in ("/aufgaben", "/status"):
            self.send_error(HTTPStatus.NOT_FOUND)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 4096:
                raise ValueError
            fields = parse_qs(self.rfile.read(length).decode("utf-8"), max_num_fields=4)
            if self.path == "/aufgaben":
                title = fields["titel"][0].strip()
                if not 1 <= len(title) <= 100:
                    raise ValueError
                due = date.fromisoformat(fields["faellig_am"][0]).isoformat()
                with database() as connection:
                    connection.execute(
                        "INSERT INTO aufgabe (titel, faellig_am) VALUES (?, ?)", (title, due)
                    )
            else:
                task_id = int(fields["id"][0])
                done = fields["erledigt"][0]
                if not 0 < task_id <= 2**63 - 1 or done not in ("0", "1"):
                    raise ValueError
                with database() as connection:
                    updated = connection.execute(
                        "UPDATE aufgabe SET erledigt = ? WHERE id = ?", (int(done), task_id)
                    ).rowcount
                if not updated:
                    self.send_error(HTTPStatus.NOT_FOUND)
                    return
        except (KeyError, ValueError):
            self.page("Bitte gib einen Titel und ein gültiges Datum ein." if self.path == "/aufgaben"
                      else "Ungültige Statusänderung.", HTTPStatus.BAD_REQUEST)
            return
        self.send_response(HTTPStatus.SEE_OTHER)
        self.send_header("Location", "/")
        self.end_headers()


if __name__ == "__main__":
    with database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS aufgabe (
                id INTEGER PRIMARY KEY,
                titel TEXT NOT NULL,
                faellig_am TEXT NOT NULL,
                erledigt INTEGER NOT NULL DEFAULT 0 CHECK (erledigt IN (0, 1))
            )
        """)
    address = ("127.0.0.1", 8000)
    with ThreadingHTTPServer(address, TrackerHandler) as server:
        print("Hausaufgaben-Tracker: http://127.0.0.1:8000", flush=True)
        server.serve_forever()
