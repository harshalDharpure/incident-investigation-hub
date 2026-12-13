import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlsplit
from engine import run

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            values = parse_qs(urlsplit(self.path).query).get('case', [])
            if len(values) != 1: raise ValueError('Choose one predefined case')
            result, status = run(values[0]), 200
        except ValueError as error:
            result, status = {'error':str(error)}, 400
        body = json.dumps(result).encode()
        self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(body)
