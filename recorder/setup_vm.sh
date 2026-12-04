#!/usr/bin/env bash
# One-shot setup of the always-on footprint recorder on a fresh Ubuntu VM (Oracle Cloud Always Free, any region outside the US).
#   bash setup_vm.sh <name>.duckdns.org <duckdns-token> [SYMBOLS]
# What it does: installs Python + Caddy, keeps the DuckDNS name pointed at this server, downloads recorder/footprint_recorder.py from the
# public repo, runs it as a service that restarts on its own (7 days of minutes kept in SQLite), puts HTTPS in front of it (Caddy +
# Let's Encrypt), opens ports 80 / 443 in the VM firewall, and finishes by calling /health. Safe to run again (it overwrites its own files).
# Guide (Arabic, step by step): docs/HOSTING_RECORDER.md. Public market data only: no keys, no orders.
set -euo pipefail

DOMAIN="${1:?usage: bash setup_vm.sh <name>.duckdns.org <duckdns-token> [SYMBOLS]}"
DUCK_TOKEN="${2:?usage: bash setup_vm.sh <name>.duckdns.org <duckdns-token> [SYMBOLS]}"
SYMBOLS="${3:-BTC-USDT,ETH-USDT,SOL-USDT,XRP-USDT,DOGE-USDT}"
SUB="${DOMAIN%%.duckdns.org}"
RAW="https://raw.githubusercontent.com/saudmoto6868-oss/ai-trading-dashboard/main/recorder"

echo "== 1/6 packages"
sudo apt-get update -y
sudo apt-get install -y python3-venv curl ca-certificates gnupg
if ! sudo apt-get install -y caddy; then   # older Ubuntu: Caddy's own repository
  sudo apt-get install -y debian-keyring debian-archive-keyring apt-transport-https
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo gpg --batch --yes --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
  curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list >/dev/null
  sudo apt-get update -y && sudo apt-get install -y caddy
fi

echo "== 2/6 DuckDNS: $DOMAIN -> this server (now and every 5 minutes)"
echo "*/5 * * * * root curl -fsS 'https://www.duckdns.org/update?domains=${SUB}&token=${DUCK_TOKEN}&ip=' >/dev/null 2>&1" | sudo tee /etc/cron.d/duckdns >/dev/null
sudo chmod 600 /etc/cron.d/duckdns
[ "$(curl -fsS "https://www.duckdns.org/update?domains=${SUB}&token=${DUCK_TOKEN}&ip=")" = "OK" ] || { echo "DuckDNS said no: check the name and the token"; exit 1; }

echo "== 3/6 recorder"
id fprec >/dev/null 2>&1 || sudo useradd --system --home /var/lib/fp-recorder --create-home --shell /usr/sbin/nologin fprec
sudo mkdir -p /opt/fp-recorder
sudo curl -fsSL "$RAW/footprint_recorder.py" -o /opt/fp-recorder/footprint_recorder.py
sudo curl -fsSL "$RAW/requirements.txt" -o /opt/fp-recorder/requirements.txt
sudo python3 -m venv /opt/fp-recorder/venv
sudo /opt/fp-recorder/venv/bin/pip install -q -r /opt/fp-recorder/requirements.txt

echo "== 4/6 service (starts on boot, restarts if it stops)"
sudo tee /etc/systemd/system/fp-recorder.service >/dev/null <<EOF
[Unit]
Description=Footprint recorder (OKX public trades -> 1-minute x price, 7 days)
After=network-online.target
Wants=network-online.target

[Service]
User=fprec
Environment=SYMBOLS=${SYMBOLS}
Environment=PORT=8080
Environment=DB=/var/lib/fp-recorder/fp.sqlite
ExecStart=/opt/fp-recorder/venv/bin/python /opt/fp-recorder/footprint_recorder.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now fp-recorder
sudo systemctl restart fp-recorder

echo "== 5/6 HTTPS (Caddy + Let's Encrypt) and firewall"
echo "${DOMAIN} {
	encode gzip
	reverse_proxy 127.0.0.1:8080
}" | sudo tee /etc/caddy/Caddyfile >/dev/null
for p in 80 443; do   # Oracle's Ubuntu images block everything but 22 in iptables
  sudo iptables -C INPUT -p tcp --dport "$p" -j ACCEPT 2>/dev/null || sudo iptables -I INPUT 5 -p tcp --dport "$p" -j ACCEPT
done
if command -v netfilter-persistent >/dev/null; then sudo netfilter-persistent save; fi
sudo systemctl enable --now caddy
sudo systemctl reload caddy || sudo systemctl restart caddy

echo "== 6/6 check"
sleep 20
curl -fsS "http://127.0.0.1:8080/health" && echo
if curl -fsS --max-time 60 "https://${DOMAIN}/health"; then
  echo
  echo "DONE. In Streamlit Secrets put:   FOOTPRINT_SERVER_URL = \"https://${DOMAIN}\""
else
  echo
  echo "The recorder runs, but https://${DOMAIN} is not reachable yet. Usual cause: ports 80 / 443 not opened in the Oracle"
  echo "console (Networking > VCN > Security List > Ingress rules). Open them, wait a minute, then: sudo systemctl restart caddy"
fi
