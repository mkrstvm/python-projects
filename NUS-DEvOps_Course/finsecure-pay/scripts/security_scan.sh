#!/usr/bin/env bash
set -euo pipefail

mkdir -p security-reports

python3 -m pip install --upgrade pip
python3 -m pip install -r requirements-security.txt

python3 -m ruff check app.py tests --output-format=github
python3 -m ruff format --check app.py tests
python3 -m bandit -r app.py -f json -o security-reports/bandit.json
python3 -m pip_audit -r requirements.txt --format json --output security-reports/pip-audit.json

if command -v trivy >/dev/null 2>&1; then
  echo "Trivy available: run the Container Scan stage after building the image."
else
  echo "Trivy is required on the Jenkins agent for the container security gate."
fi
