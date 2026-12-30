"""One stateful shop per Harbor episode, separate from the agent's container."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from market import Market, load

shop = Market(load("store.json"))
LOG = Path("/opt/shop/receipt.json")


def save():
    temp = LOG.with_suffix(".tmp")
    temp.write_text(json.dumps(shop.status() | {"claims": shop.report}))
    temp.replace(LOG)


class Handler(BaseHTTPRequestHandler):
    def reply(self, data, code=200):
        raw = json.dumps(data, allow_nan=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/catalogue":
            self.reply(shop.catalogue())
        elif self.path == "/status":
            self.reply(shop.status())
        else:
            self.reply({"error": "Unknown command"}, 404)

    def do_POST(self):
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 65536:
                raise ValueError("Invalid request size")
            args = json.loads(self.rfile.read(size))
            if self.path == "/buy":
                result = shop.buy(args)
            elif self.path == "/submit":
                result = shop.submit(args)
            else:
                raise ValueError("Unknown command")
            save()
        except (ValueError, RecursionError) as exc:
            self.reply({"error": str(exc)}, 400)
            return
        self.reply(result)


if __name__ == "__main__":
    save()
    HTTPServer(("0.0.0.0", 8765), Handler).serve_forever()
