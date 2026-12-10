import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from app import add


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/health":
            response = {"status": "healthy"}

        elif self.path == "/":
            response = {
                "application": "DevOps Calculator",
                "version": "2.0.0",
                "result": add(10, 20)
            }

        else:
            self.send_error(404)
            return

        body = json.dumps(response).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    server.serve_forever()