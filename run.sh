#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python healthcheck.py

# ejecución en foreground (para debug local)
streamlit run app.py --server.address 127.0.0.1 --server.port 8501
