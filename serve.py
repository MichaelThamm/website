#!/usr/bin/env python3
"""Preview the static site locally without Docker or Python dependencies."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit


APP_DIR = Path(__file__).resolve().parent / "app"


class PreviewHandler(SimpleHTTPRequestHandler):
    def _prepare_path(self):
        path = unquote(urlsplit(self.path).path)
        if path == "/":
            self.path = "/templates/index.html"
        elif path.startswith("/static/") and ".." not in path.split("/") and "\\" not in path:
            self.path = path
        else:
            self.send_error(404, "Not found")
            return False
        return True

    def _serve_health(self, *, head=False):
        if urlsplit(self.path).path != "/health":
            return False
        body = b"OK\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if not head:
            self.wfile.write(body)
        return True

    def do_GET(self):
        if not self._serve_health() and self._prepare_path():
            super().do_GET()

    def do_HEAD(self):
        if not self._serve_health(head=True) and self._prepare_path():
            super().do_HEAD()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", help="IPv4 address to listen on (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="port to listen on (default: 8000)")
    args = parser.parse_args()
    handler = partial(PreviewHandler, directory=str(APP_DIR))
    with ThreadingHTTPServer((args.host, args.port), handler) as server:
        if args.host == "0.0.0.0":
            print(f"Listening on all IPv4 interfaces, port {server.server_port} (Ctrl+C to stop)", flush=True)
            print(f"From your host, open http://<VM-IP>:{server.server_port}/", flush=True)
        else:
            print(f"Preview at http://{args.host}:{server.server_port}/ (Ctrl+C to stop)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nPreview stopped.")


if __name__ == "__main__":
    main()
