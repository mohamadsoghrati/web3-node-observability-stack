import os, json, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
CHAT = os.getenv("TELEGRAM_CHAT_ID", "").strip()

def send(text):
    if not TOKEN or not CHAT:
        print("EMPTY TOKEN OR CHAT ID", flush=True)
        return
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    body = json.dumps({"chat_id": CHAT, "text": text, "parse_mode": "HTML"}).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=10)
        print("SENT OK", flush=True)
    except Exception as e:
        print(f"ERROR: {e}", flush=True)

class H(BaseHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(n).decode("utf-8"))
        for a in data.get("alerts", []):
            st = a.get("status", "").upper()
            sm = a.get("annotations", {}).get("summary", "Alert")
            ds = a.get("annotations", {}).get("description", "")
            send(f"[{st}] <b>{sm}</b>\n{ds}")
        self.send_response(200)
        self.end_headers()

HTTPServer(("0.0.0.0", 8080), H).serve_forever()
