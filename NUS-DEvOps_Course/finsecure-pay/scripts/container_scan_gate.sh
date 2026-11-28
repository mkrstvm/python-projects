#!/usr/bin/env bash
set -euo pipefail

IMAGE="${1:?Usage: container_scan_gate.sh IMAGE[:TAG]}"
REPORT="security-reports/trivy-${2:-image}.json"
mkdir -p security-reports

trivy image --quiet --format json --output "$REPORT" --severity HIGH,CRITICAL "$IMAGE"

CRITICAL=$(python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); print(sum(1 for r in d.get("Results",[]) for v in r.get("Vulnerabilities",[]) if v.get("Severity") == "CRITICAL"))' "$REPORT")
HIGH=$(python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); print(sum(1 for r in d.get("Results",[]) for v in r.get("Vulnerabilities",[]) if v.get("Severity") == "HIGH"))' "$REPORT")

python3 - <<PY
import json
report = json.load(open("$REPORT"))
summary = {"critical": int("$CRITICAL"), "high": int("$HIGH")}
json.dump(summary, open("security-reports/trivy-summary.json", "w"), indent=2)
PY

printf 'Trivy findings: critical=%s high=%s\n' "$CRITICAL" "$HIGH"
if (( CRITICAL > 0 || HIGH > 0 )); then
  echo "SECURITY GATE BLOCKED: $CRITICAL critical and $HIGH high-severity findings"
  exit 1
fi

echo "SECURITY GATE PASSED"
