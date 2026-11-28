# Assignment 13.1 — Observability Setup Report

## Objective
Instrument a Python microservice, collect its metrics with Prometheus, visualize them in Grafana, and add an alert for high latency.

## Artifacts
- `app.py` — instrumented Flask microservice exposing `/metrics`.
- `prometheus.yml` — Prometheus scrape configuration (scrapes `localhost:8080/metrics`).
- `alerts.yml` — Prometheus alert rules (`HighRequestLatency`).
- `grafana-dashboard.json` — minimal Grafana dashboard for request rate, p95 latency, and error rate.

## Installation & Run (concise)

1) Python service

```bash
cd /Volumes/tech/python-projects/NUS-DEvOps_Course/module13/assignment13.1
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install Flask prometheus-client
python app.py
# service runs on http://0.0.0.0:8080
```

2) Prometheus (use Homebrew binary on macOS)

```bash
# stop any existing Homebrew service if running
brew services stop prometheus

# start Prometheus using the assignment config
/opt/homebrew/Cellar/prometheus/3.13.0/bin/prometheus \
  --config.file=/Volumes/tech/python-projects/NUS-DEvOps_Course/module13/assignment13.1/prometheus.yml \
  --web.listen-address=127.0.0.1:9090
```

3) Grafana

Start Grafana (already running in the environment at `http://localhost:3000`). Configure Prometheus as a data source pointing to `http://localhost:9090` and import `grafana-dashboard.json`. This can be done via the UI or Grafana HTTP API (used here during setup).

## Key Configurations

- `prometheus.yml` (important excerpt):

```yaml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'python-microservice'
    metrics_path: /metrics
    static_configs:
      - targets: ['localhost:8080']
```

- `alerts.yml` (HighRequestLatency):

```yaml
groups:
  - name: service-alerts
    rules:
      - alert: HighRequestLatency
        expr: histogram_quantile(0.95, sum by (le) (rate(http_request_duration_seconds_bucket[5m]))) > 0.5
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "95th percentile latency > 500ms for 5 minutes"
```

## How the pieces bind (summary)

- `app.py` increments a Counter `http_requests_total{method,status_code}` and observes latency into `http_request_duration_seconds` (Histogram). These are exposed at `/metrics` via `prometheus_client.generate_latest()`.
- Prometheus pulls (scrapes) that endpoint every 15s, parses the text exposition format into time series (metric name + labelset → samples), and stores them in its TSDB.
- Grafana queries Prometheus with PromQL expressions (examples below) to render dashboard panels.

## PromQL used in dashboard

- Request rate (requests/sec):
  `sum(rate(http_requests_total[5m]))`
- 95th percentile latency (seconds):
  `histogram_quantile(0.95, sum by (le) (rate(http_request_duration_seconds_bucket[5m])))`
- Error rate (%):
  `100 * sum(rate(http_requests_total{status_code=~"5.."}[5m])) / sum(rate(http_requests_total[5m]))`

## Verification commands

Check app metrics:
```bash
curl -s http://127.0.0.1:8080/metrics | sed -n '1,80p'
```

Inspect Prometheus targets:
```bash
curl -sS http://localhost:9090/api/v1/targets | python3 -m json.tool
```

Run example PromQL queries (instant):
```bash
curl -sS 'http://localhost:9090/api/v1/query?query=sum%28rate%28http_requests_total%5B5m%5D%29%29' | python3 -m json.tool
curl -sS 'http://localhost:9090/api/v1/query?query=histogram_quantile%280.95%2C%20sum%20by%20%28le%29%20%28rate%28http_request_duration_seconds_bucket%5B5m%5D%29%29%29%29' | python3 -m json.tool
```

## Escalation Policy (concise)

1) Trigger: `HighRequestLatency` fires when p95 latency > 500 ms for 5 minutes.

2) Immediate actions (first 5 minutes):
- On alert fire, notify on-call (Pager/Slack) with alert summary and dashboard link.
- Triage: check recent deploys, error-rate panel, and Prometheus target health.

3) Mitigation steps (first 30 minutes):
- If caused by load: scale replicas or throttle incoming traffic.
- If caused by an application regression: roll back recent deploy or apply hotfix.
- If caused by downstream (DB) latency: investigate and open incident with DB owner.

4) Escalation (if >30 minutes unresolved):
- Escalate to service owner and engineering manager, include timeline and actions taken.

5) Post-incident: create an incident report with root cause, fix, and preventive actions (e.g., add additional monitoring, increase histogram buckets, or adjust SLOs).

## Submission checklist

- `app.py` (instrumented)
- `prometheus.yml`
- `alerts.yml`
- `grafana-dashboard.json` (minimal)
- `report.md` (this file)
- Screenshots: `/metrics` output, Grafana panels, and active alert (capture from UI)

---
This document is concise and contains the exact commands and config snippets needed to reproduce the environment and verify the monitoring pipeline.
