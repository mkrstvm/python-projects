#!/usr/bin/env bash
set -euo pipefail

IMAGE_TAG="${1:?Usage: rollout.sh IMAGE_TAG}"
NAMESPACE="${2:-finsecure-pay}"
DEPLOYMENT="${3:-finsecure-pay}"
IMAGE="muralee84/finsecure-pay:${IMAGE_TAG}"

kubectl set image "deployment/${DEPLOYMENT}" "finsecure-pay=${IMAGE}" -n "$NAMESPACE"
kubectl rollout status "deployment/${DEPLOYMENT}" -n "$NAMESPACE" --timeout=5m
kubectl get pods -n "$NAMESPACE" -l app="$DEPLOYMENT" -o wide
