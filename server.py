import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from nexus import search, ask
from registry import pick


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/ask":
            self.send_json(404, {"error": "use /ask?q=your+question"})
            return
        params = parse_qs(parsed.query)
        question = params.get("q", [""])[0]
        keyword = params.get("keyword", ["frobnicate"])[0]
        if not question:
            self.send_json(400, {"error": "missing q"})
            return
        model = pick()
        row = search(keyword)
        if row is None:
            data = {"answer": ask(model, question), "source": None, "model": model}
        else:
            prompt = "Use only this evidence to answer.\nEvidence: " + row[0] + "\nQuestion: " + question
            data = {"answer": ask(model, prompt), "source": row[1], "model": model}
        self.send_json(200, data)

    def send_json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8765), Handler)
    print("NEXUS API on http://127.0.0.1:8765")
    server.serve_forever()