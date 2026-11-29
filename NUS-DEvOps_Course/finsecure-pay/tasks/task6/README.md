# Task 6 — Monitoring, Alerting and Logging

Implementation:
- `monitoring/prometheus.yaml` — Kubernetes pod discovery and scrape configuration
- `monitoring/prometheus-alerts.yaml` — target availability and validation failure alerts
- `monitoring/alertmanager.yaml` — Jenkins webhook routing
- `monitoring/grafana-dashboard.json` — operations dashboard
- `k8s/monitoring.yaml` — Prometheus, Alertmanager, Grafana deployments and Services
- `k8s/kustomization.yaml` — Task 6 resources included in the application deployment

## Deploy and validate

```bash
kubectl apply -k k8s/
kubectl rollout status deployment/prometheus -n finsecure-pay --timeout=5m
kubectl rollout status deployment/alertmanager -n finsecure-pay --timeout=5m
kubectl rollout status deployment/grafana -n finsecure-pay --timeout=5m
kubectl port-forward -n finsecure-pay service/prometheus 9090:9090
kubectl port-forward -n finsecure-pay service/grafana 3000:3000
kubectl port-forward -n finsecure-pay service/alertmanager 9093:9093
```

Open Prometheus at http://127.0.0.1:9090, Grafana at http://127.0.0.1:3000, and Alertmanager at http://127.0.0.1:9093.

Generate controlled validation failures:

```bash
kubectl port-forward -n finsecure-pay service/finsecure-pay 8081:80
SERVICE_URL=http://127.0.0.1:8081 ./scripts/trigger_alert.sh
```

## Evidence

- [Metrics runtime evidence](evidence/metrics-runtime.txt)
- [Metrics runtime screenshot](evidence/metrics-results.png)
- [Complete evidence inventory](../evidence-inventory.md)
