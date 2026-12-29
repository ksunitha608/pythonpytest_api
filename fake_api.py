"""A tiny local API so the tests run anywhere, with no internet."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = "secret-token"
CUSTOMERS = {
    1: {"id": 1, "name": "Sunitha", "email": "sunitha@example.com"},
    2: {"id": 2, "name": 123, "email": "bad@example.com"},      # wrong type on purpose
}


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get("Authorization") != f"Bearer {TOKEN}":
            return self._send(401, {"error": "unauthorized"})
        parts = self.path.strip("/").split("/")
        if len(parts) == 2 and parts[0] == "customers":
            if not parts[1].isdigit():
                return self._send(400, {"error": "id must be a number"})
            customer = CUSTOMERS.get(int(parts[1]))
            if customer is None:
                return self._send(404, {"error": "not found"})
            return self._send(200, customer)
        self._send(404, {"error": "not found"})

    def log_message(self, *args):
        pass


def start(port=0):
    server = HTTPServer(("127.0.0.1", port), Handler)
    import threading
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server
