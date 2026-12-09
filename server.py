"""Serve only the bundled page and the K12 probe endpoints."""

import json
import os
import re
import signal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 8080
INDEX = Path(__file__).with_name("index.html").read_bytes()


def reply(target, commit):
    path = target.partition("?")[0]
    if path == "/":
        return 200, "text/html; charset=utf-8", INDEX
    if path == "/healthz":
        return 200, "application/json", b'{"ok":true}'
    if path == "/version":
        body = json.dumps({"version": commit}, separators=(",", ":")).encode("ascii")
        return 200, "application/json", body
    return 404, "text/plain; charset=utf-8", b"Not found\n"


class Handler(BaseHTTPRequestHandler):
    timeout = 5

    def do_GET(self):
        status, content_type, body = reply(self.path, self.server.commit)
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, _format, *_args):
        # Do not record request URLs or client addresses.
        pass


def stop(_signum, _frame):
    raise SystemExit(0)


def main():
    commit = os.environ.get("K12_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("K12_COMMIT must be the full Git SHA")
    signal.signal(signal.SIGTERM, stop)
    with ThreadingHTTPServer(("0.0.0.0", PORT), Handler) as server:
        server.commit = commit
        server.serve_forever()


if __name__ == "__main__":
    main()
