#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="${1:-finsecure-pay}"
SERVICE_URL="${SERVICE_URL:-http://finsecure-pay.${NAMESPACE}.svc.cluster.local}"

for i in {1..120}; do
  curl --fail --silent --show-error \
    -X POST "${SERVICE_URL}/validate" \
    -H 'Content-Type: application/json' \
    -d '{"transactionId":"ALERT-DEMO","sourceAccount":"ACC-1001","destinationAccount":"ACC-1001","amount":"10.00","currency":"USD"}' \
    >/dev/null || true
done

echo "Sent 120 invalid validation requests; FinSecureHighValidationFailureRate may now fire."
