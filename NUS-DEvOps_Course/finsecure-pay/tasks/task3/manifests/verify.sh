#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="finsecure-pay"

kubectl apply -k k8s/
kubectl rollout status deployment/finsecure-pay -n "$NAMESPACE" --timeout=5m
kubectl get configmap finsecure-pay-config -n "$NAMESPACE"
kubectl get deployment finsecure-pay -n "$NAMESPACE"
kubectl get pods -n "$NAMESPACE" -l app=finsecure-pay -o wide
kubectl get service finsecure-pay -n "$NAMESPACE" -w
