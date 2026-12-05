#!/usr/bin/env python3
"""
Simple local web server for Math Pop!
Automatically finds an available port starting at 8080 and opens the web app in your browser.
"""
import http.server
import os
import posixpath
import socketserver
import sys
import urllib.parse
import webbrowser
from pathlib import Path

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8080
ROOT_DIR = Path(__file__).resolve().parent
JS_DIR = (ROOT_DIR / "js").resolve()
ALLOWED_ROOT_FILES = {"index.html", "style.css", "app.js"}


class LocalTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT_DIR), **kwargs)

    def log_message(self, format, *args):
        sys.stderr.write(f"[{self.log_date_time_string()}] {format % args}\n")
        sys.stderr.flush()

    def list_directory(self, path):
        self.send_error(http.HTTPStatus.FORBIDDEN, "Directory listing is disabled")
        return None

    def _resolve_allowed_file(self):
        raw_path = urllib.parse.urlsplit(self.path).path
        decoded = urllib.parse.unquote(raw_path)
        norm_path = posixpath.normpath(decoded).lstrip("/")

        if norm_path in ("", "."):
            rel_path = Path("index.html")
        else:
            rel_path = Path(norm_path)

        if rel_path.is_absolute() or any(
            part.startswith(".") or part == ".." for part in rel_path.parts
        ):
            return None

        candidate = (ROOT_DIR / rel_path).resolve()
        if not candidate.is_file():
            return None

        if rel_path.as_posix() in ALLOWED_ROOT_FILES and candidate.parent == ROOT_DIR:
            return candidate

        if candidate.is_relative_to(JS_DIR) and candidate.suffix == ".js":
            return candidate

        return None

    def translate_path(self, path):
        resolved = self._resolve_allowed_file()
        if resolved is None:
            return str(ROOT_DIR / "__blocked__")
        return str(resolved)

    def send_head(self):
        if self._resolve_allowed_file() is None:
            self.send_error(http.HTTPStatus.NOT_FOUND, "File not found")
            return None
        return super().send_head()


def find_available_port(start_port=DEFAULT_PORT, max_attempts=50):
    for port in range(start_port, start_port + max_attempts):
        try:
            with LocalTCPServer((DEFAULT_HOST, port), None):
                return port
        except OSError:
            continue
    return start_port


def main():
    os.chdir(ROOT_DIR)
    port = find_available_port(DEFAULT_PORT)
    url = f"http://{DEFAULT_HOST}:{port}"

    with LocalTCPServer((DEFAULT_HOST, port), QuietHandler) as httpd:
        print(f"\n=======================================================", flush=True)
        print(f"🎉 Math Pop! is running locally at: {url}", flush=True)
        print(f"⌨️  Press Ctrl+C to stop the server.", flush=True)
        print(f"=======================================================\n", flush=True)

        if "--no-browser" not in sys.argv:
            try:
                webbrowser.open(url)
            except Exception as e:
                print(f"Could not launch browser automatically: {e}", flush=True)

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server. Happy learning!", flush=True)


if __name__ == "__main__":
    main()
