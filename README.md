# Web3 Node Observability & Alerting Stack

A production-ready, lightweight observability stack designed for **Blockchain Node Operators**, **RPC Providers**, and **Web3 Infrastructure Teams**.

Built with **Prometheus, Grafana, Alertmanager, Node Exporter**, and a custom **RPC Health Exporter** to monitor system resources, sync lag, peer count, and endpoint latency in real time.

## Key Features
- **Zero-Config Grafana Provisioning:** Automatically connects Prometheus datasources on startup.
- **Custom RPC Health Exporter:** Measures eth_blockNumber latency and sync status.
- **Proactive Alerting:** Pre-configured alert rules for disk saturation, high CPU/RAM load, node downtime, and block lag.
- **Containerized & Isolated:** Ready to deploy on any Ubuntu/Debian VPS using Docker Compose.

## Quick Start

1. Clone the repository:
   git clone [https://github.com/mohamadsoghrati/web3-node-observability-stack.git](https://github.com/mohamadsoghrati/web3-node-observability-stack.git)
   cd web3-node-observability-stack

2. Configure environment variables:
   cp .env.example .env
   nano .env

3. Launch the stack:
   docker compose up -d

4. Access Dashboards:
   - Grafana: http://<SERVER_IP>:3000 (Default user: admin)
   - Prometheus: http://<SERVER_IP>:9090

## Security Best Practices
- Always restrict ports 3000, 9090, and 9093 using UFW/iptables or bind them to 127.0.0.1 behind an SSH tunnel or reverse proxy with TLS.
- Never commit your actual .env file containing Telegram bot tokens or chat IDs.
