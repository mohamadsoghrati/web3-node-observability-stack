import os
import json
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

def send_telegram(msg):
    if not BOT_TOKEN or not CHAT_ID:
        return
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = json.dumps({\"chat_id\": CHAT_ID, \"text\": msg, \"parse_mode\": \"HTML\"}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={\"Content-Type\": \"application/json\"})
    try:
        urllib.request.urlopen(req, timeout=10)
    except Exception as e:
        print(f"Telegram error: {e}")

class WebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8")
        payload = json.loads(body)
        for alert in payload.get("alerts", []):
            status = alert.get("status", "").upper()
            summary = alert.get("annotations", {}).get("summary", "Alert")
            desc = alert.get("annotations", {}).get("description", "")
            icon = "\uD83E\uDD25"  if status == "FIRING" else "\u2705"
            msg = f"{icon} <b>[{status}] {summary}</b>\ndescription: {desc}"
            send_telegram(msg)
        self.send_response(200)
        self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), WebhookHandler)
    print("Telegram bridge listening on 8080...")
    server.serve_forever()
