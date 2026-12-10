"""Local synthetic HTTP event API. No broker connection."""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

def process(db, event):
    if not isinstance(event, dict) or not isinstance(event.get("id"), str) or not event["id"].strip() or len(event["id"]) > 100 or event.get("action") not in ("START", "STOP"):
        return 400, {"status": "INVALID"}
    with sqlite3.connect(db) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS events (id TEXT PRIMARY KEY, action TEXT NOT NULL)")
        cursor = conn.execute("INSERT OR IGNORE INTO events VALUES (?, ?)", (event["id"], event["action"]))
        return (201, {"status": "SIMULATED"}) if cursor.rowcount else (409, {"status": "DUPLICATE"})

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/events":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4096:
                raise ValueError()
            event = json.loads(self.rfile.read(size))
            status, result = process("demo.sqlite", event)
        except (ValueError, UnicodeError):
            status, result = 400, {"status": "INVALID"}
        body = json.dumps(result).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
