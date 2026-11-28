#!/usr/bin/env bash
set -euo pipefail

# Controlled evidence-only finding. Restore the image gate configuration after demonstration.
mkdir -p security-reports
cat > security-reports/controlled-finding.json <<'EOF'
{
  "Results": [
    {
      "Target": "controlled-remediation-demo",
      "Vulnerabilities": [
        {"Severity": "CRITICAL", "VulnerabilityID": "CVE-DEMO-001", "PkgName": "demo-package"}
      ]
    }
  ]
}
EOF

CRITICAL=$(python3 -c 'import json; d=json.load(open("security-reports/controlled-finding.json")); print(sum(1 for r in d["Results"] for v in r["Vulnerabilities"] if v["Severity"] == "CRITICAL"))')
if [[ "$CRITICAL" -gt 0 ]]; then
  echo "SECURITY GATE BLOCKED: controlled critical finding $CRITICAL"
  exit 1
fi
