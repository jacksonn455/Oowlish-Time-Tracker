#!/usr/bin/env bash
# One-time (and re-runnable) setup for the Oracle VM (Ubuntu 22.04 x86_64).
# Installs Google Chrome, creates the virtualenv, installs dependencies and installs the cron jobs.
# Usage, from the repo root on the server:  bash deploy/setup_server.sh
set -euo pipefail

APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$APP_DIR"

echo "==> Google Chrome"
if ! command -v google-chrome >/dev/null 2>&1; then
  tmp="$(mktemp -d)"
  wget -q -O "$tmp/chrome.deb" https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
  sudo apt-get update -qq
  sudo apt-get install -y -qq "$tmp/chrome.deb"
  rm -rf "$tmp"
fi
google-chrome --version

echo "==> Python virtualenv"
if ! python3 -c 'import ensurepip' >/dev/null 2>&1; then
  sudo apt-get install -y -qq python3-venv
fi
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r requirements.txt

mkdir -p logs

[ -f .env ] || echo "AVISO: crie o arquivo $APP_DIR/.env com USER e PASSWORD (veja .env.example)"

echo "==> Cron"
bash "$APP_DIR/deploy/install_cron.sh"

echo "==> Pronto. Teste manual: .venv/bin/python main.py"
