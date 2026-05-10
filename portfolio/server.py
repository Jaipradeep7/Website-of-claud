#!/usr/bin/env python3
"""
Simple Python HTTP server for the portfolio website.
No frameworks needed — just Python's built-in http.server module.

Run with:
    python3 server.py

Then open: http://localhost:8080
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path

# ── Config ──
PORT = 8080
DIRECTORY = Path(__file__).parent  # Serve from the portfolio folder


class PortfolioHandler(http.server.SimpleHTTPRequestHandler):
    """Custom request handler with logging and MIME type support."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)

    def log_message(self, format, *args):
        """Pretty-print request logs."""
        status = args[1] if len(args) > 1 else "?"
        color = "\033[32m" if str(status).startswith("2") else "\033[33m"
        reset = "\033[0m"
        print(f"  {color}{args[1]}{reset}  {self.path}")

    def end_headers(self):
        """Add security & caching headers."""
        self.send_header("Cache-Control", "public, max-age=3600")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def do_GET(self):
        """Serve files; return index.html for unknown routes (SPA fallback)."""
        path = DIRECTORY / self.path.lstrip("/")
        if not path.exists() or not path.is_file():
            # Fallback to index.html
            self.path = "/index.html"
        super().do_GET()


def run():
    os.chdir(DIRECTORY)

    with socketserver.TCPServer(("", PORT), PortfolioHandler) as httpd:
        print("\n" + "─" * 44)
        print("  🐍  Portfolio Server  ")
        print("─" * 44)
        print(f"  Local:    http://localhost:{PORT}")
        print(f"  Root:     {DIRECTORY}")
        print("  Stop:     Ctrl + C")
        print("─" * 44 + "\n")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n  Server stopped. Goodbye!\n")
            sys.exit(0)


if __name__ == "__main__":
    run()
