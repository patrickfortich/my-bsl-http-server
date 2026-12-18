from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


ABOUT_PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>About | BSL HTTP Server</title>
  <style>
    body { margin: 0; padding: 3rem 1rem; background: #f2f7f6; color: #17323b; font: 16px/1.7 system-ui, sans-serif; }
    main { max-width: 720px; margin: auto; padding: 2rem; background: #fff; border: 1px solid #dce8e5; border-radius: 1rem; }
    a { color: #0f766e; }
  </style>
</head>
<body>
  <main>
    <p>ABOUT THE PROJECT</p>
    <h1>HTTP routing with BSL</h1>
    <p>This project demonstrates a small HTTP server written in the Bonezegei
    Scripting Language and its socket library.</p>
    <p>The server routes requests to a welcome page, this project information
    page, or a custom 404 page.</p>
    <p><a href="/">Return to the landing page</a></p>
  </main>
</body>
</html>
"""

NOT_FOUND_PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>404 | BSL HTTP Server</title>
  <style>
    body { margin: 0; padding: 3rem 1rem; background: #f2f7f6; color: #17323b; font: 16px/1.7 system-ui, sans-serif; }
    main { max-width: 720px; margin: auto; padding: 2rem; background: #fff; border: 1px solid #dce8e5; border-radius: 1rem; }
    h1 { color: #be123c; }
    a { color: #0f766e; }
  </style>
</head>
<body>
  <main>
    <h1>404 - Page not found</h1>
    <p>The requested route does not exist on this BSL HTTP Server.</p>
    <p><a href="/">Return to the landing page</a></p>
  </main>
</body>
</html>
"""


class PreviewHandler(BaseHTTPRequestHandler):
    def respond(self, status: int, body: str) -> None:
        content = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self) -> None:
        path = urlsplit(self.path).path
        if path == "/":
            body = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
            self.respond(200, body)
        elif path == "/about":
            self.respond(200, ABOUT_PAGE)
        else:
            self.respond(404, NOT_FOUND_PAGE)


if __name__ == "__main__":
    address = ("0.0.0.0", 8082)
    with ThreadingHTTPServer(address, PreviewHandler) as server:
        print(f"Preview server running at http://localhost:{address[1]}/", flush=True)
        server.serve_forever()
