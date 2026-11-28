#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="${1:-finsecure-pay}"
DEPLOYMENT="${2:-finsecure-pay}"

kubectl rollout undo "deployment/${DEPLOYMENT}" -n "$NAMESPACE"
kubectl rollout status "deployment/${DEPLOYMENT}" -n "$NAMESPACE" --timeout=5m
kubectl get pods -n "$NAMESPACE" -l app="$DEPLOYMENT" -o wide
