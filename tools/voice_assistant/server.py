#!/usr/bin/env python3
"""
Gemini Live Companion - Local Web Server (Python Zero-Dependency Alternative)
Serves the web interface and config securely on localhost.
"""

import http.server
import json
import os
import socketserver
import sys
from pathlib import Path

PORT = int(os.environ.get("PORT", 3000))
PUBLIC_DIR = Path(__file__).parent / "public"


def get_env_api_key():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if api_key:
        return api_key
    candidates = [
        Path(__file__).parent / ".env",
        Path(__file__).parent.parent / ".env",
        Path(__file__).parent.parent.parent / ".env",
    ]
    for c in candidates:
        if c.exists():
            try:
                for line in c.read_text(encoding="utf-8").splitlines():
                    if line.strip().startswith("GEMINI_API_KEY="):
                        val = line.split("=", 1)[1].strip().strip("\"'")
                        if val:
                            return val
            except Exception:
                pass
    return ""


class CompanionHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PUBLIC_DIR), **kwargs)

    def do_GET(self):
        if self.path == "/api/config":
            api_key = get_env_api_key()
            data = {
                "hasEnvKey": bool(api_key),
                "apiKey": api_key,
                "defaultModel": "gemini-3.8-live",
            }
            body = json.dumps(data).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(body)
            return

        if self.path == "/api/health":
            body = json.dumps({"status": "ok"}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        super().do_GET()

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()


def run():
    port = PORT
    for _ in range(10):
        try:
            with socketserver.TCPServer(("127.0.0.1", port), CompanionHandler) as httpd:
                print("\n========================================================")
                print("  🎙️  Gemini Live Companion (gemini-3.8-live)")
                print("========================================================")
                print(f"  Local URL:    http://localhost:{port}")
                print(f"  Model:        gemini-3.8-live (WebSockets)")
                print(f"  Env API Key:  {'Found (Auto-loaded)' if get_env_api_key() else 'Not set (Enter in UI)'}")
                print("--------------------------------------------------------")
                print("  Open in browser or pin alongside VS Code!")
                print("  Press Ctrl+C to stop.")
                print("========================================================\n")
                httpd.serve_forever()
                break
        except OSError as e:
            if "Address already in use" in str(e):
                port += 1
            else:
                raise


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\nCompanion server stopped.")
