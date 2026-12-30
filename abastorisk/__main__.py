from __future__ import annotations

import argparse
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .analysis import ROOT, analyze


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT / "web"), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/sources":
            path = ROOT / "data" / "SOURCES.md"
            body = path.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if parsed.path == "/api/analysis":
            q = parse_qs(parsed.query)
            try:
                result = analyze(
                    year=int(q.get("year", ["2026"])[0]),
                    hs_prefix=q.get("hs_prefix", ["080440"])[0],
                    through_month=int(q.get("through_month", ["11"])[0]),
                    loss_percent=float(q.get("loss", ["10"])[0]),
                )
                body, status = json.dumps(result, ensure_ascii=False).encode(), 200
            except (ValueError, FileNotFoundError) as exc:
                body, status = json.dumps({"error": str(exc)}, ensure_ascii=False).encode(), 400
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if parsed.path == "/":
            self.path = "/index.html"
        return super().do_GET()


def main():
    parser = argparse.ArgumentParser(prog="abastorisk", description="Stress test de concentración de importaciones")
    sub = parser.add_subparsers(dest="command")
    server = sub.add_parser("serve", help="servir interfaz local y API JSON")
    server.add_argument("--host", default="127.0.0.1")
    server.add_argument("--port", type=int, default=3000)
    parser.add_argument("--year", type=int, default=2026)
    parser.add_argument("--hs-prefix", default="080440")
    parser.add_argument("--through-month", type=int, default=11)
    parser.add_argument("--loss", type=float, default=10.0, help="pérdida hipotética porcentual del origen líder")
    args = parser.parse_args()
    if args.command == "serve":
        httpd = ThreadingHTTPServer((args.host, args.port), Handler)
        print(f"AbastoRisk Chile: http://{args.host}:{args.port}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            httpd.server_close()
    else:
        print(json.dumps(analyze(args.year, args.hs_prefix, args.through_month, args.loss), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
