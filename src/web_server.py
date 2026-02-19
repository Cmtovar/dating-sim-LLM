"""
Web Server - serves generated HTML pages for the date character's visual expressions.
Runs on localhost:8765 in a daemon thread.
"""

import os
import tempfile
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler


_PLACEHOLDER_HTML = """<!DOCTYPE html>
<html>
<head><title>Waiting...</title></head>
<body style="background:#1a1a2e;color:#eee;font-family:sans-serif;display:flex;
             align-items:center;justify-content:center;height:100vh;margin:0;">
  <p>Waiting for date character to publish a page...</p>
</body>
</html>"""

PORT = 8765


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # suppress request logs


class WebServer:
    def __init__(self):
        self._tmpdir = tempfile.mkdtemp(prefix="dating_sim_")
        self._index_path = os.path.join(self._tmpdir, "index.html")
        self._server = None
        self._thread = None
        # Write placeholder so the file exists before the server starts
        with open(self._index_path, "w", encoding="utf-8") as f:
            f.write(_PLACEHOLDER_HTML)

    def _make_handler(self):
        tmpdir = self._tmpdir

        class Handler(_QuietHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=tmpdir, **kwargs)

            def do_GET(self):
                # Inject auto-refresh script into HTML responses
                parsed_path = self.path.split("?")[0]
                if parsed_path.endswith(".html") or parsed_path in ("/", ""):
                    file_name = parsed_path.lstrip("/") or "index.html"
                    file_path = os.path.join(tmpdir, file_name)
                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            html = f.read()
                        script = "<script>setTimeout(()=>location.reload(),2000)</script>"
                        if "</body>" in html:
                            html = html.replace("</body>", script + "</body>")
                        else:
                            html += script
                        encoded = html.encode("utf-8")
                        self.send_response(200)
                        self.send_header("Content-Type", "text/html; charset=utf-8")
                        self.send_header("Content-Length", str(len(encoded)))
                        self.end_headers()
                        self.wfile.write(encoded)
                        return
                    except OSError:
                        pass
                super().do_GET()

        return Handler

    def start(self):
        handler = self._make_handler()
        self._server = HTTPServer(("localhost", PORT), handler)
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
        self._thread.start()

    def stop(self):
        if self._server:
            self._server.shutdown()
            self._server = None

    def update_page(self, html: str):
        """Atomically replace index.html with new HTML content."""
        tmp_path = self._index_path + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            f.write(html)
        os.replace(tmp_path, self._index_path)

    def get_url(self) -> str:
        return f"http://localhost:{PORT}/index.html"

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *_):
        self.stop()
