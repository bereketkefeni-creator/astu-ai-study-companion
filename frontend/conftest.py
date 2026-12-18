"""Shared test fixtures.

Having this file in `frontend/` also puts that folder on sys.path, so tests can
import `config`, `api`, `state` etc. exactly like the app does.
"""

from __future__ import annotations

import json
import socket
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest


class _Handler(BaseHTTPRequestHandler):
    # Filled in per test through the `http_server` fixture.
    routes: dict = {}
    seen_headers: list = []

    def log_message(self, *args):  # keep test output quiet
        pass

    def do_GET(self):
        type(self).seen_headers.append({k.lower(): v for k, v in self.headers.items()})
        status, body = type(self).routes.get(self.path, (404, {"detail": "Not Found"}))
        payload = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


@pytest.fixture
def http_server():
    """A tiny local HTTP server used to test the client's transport and status mapping.

    Usage: `server.routes["/health"] = (200, {...})`; `server.url` is the base URL.
    """
    handler = type("Handler", (_Handler,), {"routes": {}, "seen_headers": []})
    server = HTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    class Info:
        url = f"http://127.0.0.1:{server.server_address[1]}"
        routes = handler.routes
        seen_headers = handler.seen_headers

    yield Info
    server.shutdown()
    server.server_close()


@pytest.fixture
def closed_port_url() -> str:
    """A URL on a port where nothing is listening."""
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    return f"http://127.0.0.1:{port}"
