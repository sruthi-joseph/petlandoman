import http.server
import socketserver
import json
import os
import urllib.parse

PORT = 8080

REW_RITES = {}
REDIRECTS = {}

if os.path.exists("vercel.json"):
    try:
        with open("vercel.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            for r in data.get("rewrites", []):
                if not r["source"].endswith("(.*)"):
                    REW_RITES[r["source"]] = r["destination"]
            for r in data.get("redirects", []):
                REDIRECTS[r["source"]] = r["destination"]
    except Exception as e:
        print(f"Warning loading vercel.json: {e}")

class VercelLocalHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # Strip query parameters and hash anchors before finding path on disk
        clean_path = path.split('?', 1)[0].split('#', 1)[0]
        return super().translate_path(clean_path)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip('/')
        if not path:
            path = "/"
        
        # Check redirects
        if path in REDIRECTS:
            self.send_response(301)
            self.send_header("Location", REDIRECTS[path])
            self.end_headers()
            return

        # Match rewrites
        if path in REW_RITES:
            self.path = REW_RITES[path]
            if parsed.query:
                self.path += "?" + parsed.query
        elif not os.path.splitext(path)[1] and path != "/":
            # If requesting something like /about without extension, check if /pages/about.html exists
            page_path = os.path.join(os.getcwd(), "pages", path.lstrip('/') + ".html")
            if os.path.exists(page_path):
                self.path = "/pages" + path + ".html"
                if parsed.query:
                    self.path += "?" + parsed.query
                    
        return super().do_GET()

class ThreadingServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True

if __name__ == '__main__':
    with ThreadingServer(("", PORT), VercelLocalHandler) as httpd:
        print(f"Serving local Vercel site on http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
