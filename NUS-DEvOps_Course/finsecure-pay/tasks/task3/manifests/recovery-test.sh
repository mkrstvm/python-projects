#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="finsecure-pay"

POD=$(kubectl get pods -n "$NAMESPACE" -l app=finsecure-pay -o jsonpath='{.items[0].metadata.name}')
echo "Deleting pod: $POD"
kubectl delete pod "$POD" -n "$NAMESPACE"

kubectl wait --for=condition=Ready pods -l app=finsecure-pay -n "$NAMESPACE" --timeout=5m
kubectl get pods -n "$NAMESPACE" -l app=finsecure-pay -o wide
