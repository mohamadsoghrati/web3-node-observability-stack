import os
import time
import urllib.request
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

RPC_URL = os.getenv("RPC_ENDPOINT_URL", "http://127.0.0.1:8545")
CHAIN_NAME = os.getenv("CHAIN_NAME", "ethereum")

def check_rpc():
    payload = json.dumps({
        "jsonrpc": "2.0",
        "method": "eth_blockNumber",
        "params": [],
        "id": 1
    }).encode("utf-8")
    
    req = urllib.request.Request(
        RPC_URL,
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            latency_ms = (time.time() - start) * 1000
            block_hex = data.get("result", "0x0")
            block_num = int(block_hex, 16)
            return 1, latency_ms, block_num
    except Exception:
        return 0, 0.0, 0

class MetricsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/metrics":
            self.send_response(404)
            self.end_headers()
            return
            
        up, latency, block = check_rpc()
        output = (
            f'# HELP web3_rpc_up Whether the RPC endpoint is reachable (1 = up, 0 = down)\n'
            f'# TYPE web3_rpc_up gauge\n'
            f'web3_rpc_up{{chain="{CHAIN_NAME}"}} {up}\n'
            f'# HELP web3_rpc_latency_ms Response latency in milliseconds\n'
            f'# TYPE web3_rpc_latency_ms gauge\n'
            f'web3_rpc_latency_ms{{chain="{CHAIN_NAME}"}} {latency:.2f}\n'
            f'# HELP web3_rpc_latest_block Latest block height reported by node\n'
            f'# TYPE web3_rpc_latest_block gauge\n'
            f'web3_rpc_latest_block{{chain="{CHAIN_NAME}"}} {block}\n'
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; version=0.0.4")
        self.end_headers()
        self.wfile.write(output.encode("utf-8"))

    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 9105), MetricsHandler)
    print("RPC Health Exporter listening on port 9105...")
    server.serve_forever()
