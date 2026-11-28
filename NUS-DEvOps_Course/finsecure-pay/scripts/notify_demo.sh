#!/usr/bin/env bash
set -euo pipefail

WEBHOOK_URL="${ALERTMANAGER_WEBHOOK_URL:-}"

if [[ -z "$WEBHOOK_URL" ]]; then
  echo "Set ALERTMANAGER_WEBHOOK_URL to the Jenkins/Alertmanager notification webhook."
  echo "Controlled notification event: FinSecureHighValidationFailureRate"
  exit 2
fi

curl --fail --show-error --request POST "$WEBHOOK_URL" \
  -H 'Content-Type: application/json' \
  -d '{"status":"firing","alerts":[{"labels":{"alertname":"FinSecureHighValidationFailureRate","severity":"warning"},"annotations":{"summary":"Controlled Task 6 notification demonstration"}}]}'

echo "Notification event sent to $WEBHOOK_URL"
