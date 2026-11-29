# FinSecure Pay

Python/FastAPI transaction validation API built with pytest.

## Endpoints

- `GET /health` — service health
- `POST /validate` — validate a transaction

Example:

```bash
curl -X POST http://localhost:8080/validate \
  -H 'Content-Type: application/json' \
  -d '{"transactionId":"TXN-001","sourceAccount":"ACC-1001","destinationAccount":"ACC-2002","amount":"125.50","currency":"USD"}'
```

## Validation rules

Transaction ID, source account, destination account, positive amount, and supported currency (`USD`, `EUR`, `GBP`, `SGD`) are required. Source and destination accounts must differ.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
uvicorn app:app --host 0.0.0.0 --port 8080
```

## Task 2 — Containerisation

### Build a versioned image

```bash
docker build -t finsecure-pay:2.0.0 -t finsecure-pay:latest .
```

### Run locally

```bash
docker run --rm --name finsecure-pay -p 8080:8080 finsecure-pay:2.0.0
```

In a second terminal:

```bash
curl http://localhost:8080/health
```

Expected response:

```json
{"status":"UP","service":"FinSecure Pay"}
```

The container includes a Docker health check that calls `GET /health` every 30 seconds.

### Publish to Docker Hub

For the Docker Hub repository owned by `muralee84`:

```bash
docker login
docker tag finsecure-pay:2.0.0 muralee84/finsecure-pay:2.0.0
docker push muralee84/finsecure-pay:2.0.0
docker tag finsecure-pay:2.0.0 muralee84/finsecure-pay:latest
docker push muralee84/finsecure-pay:latest
```

Docker Hub repository: https://hub.docker.com/repositories/muralee84

Capture evidence with:

```bash
docker images finsecure-pay
docker inspect finsecure-pay:2.0.0 --format '{{json .Config.Labels}}'
docker ps --filter name=finsecure-pay
docker logs finsecure-pay
```

## Task 3 — Kubernetes and Cloud Deployment

The Kubernetes configuration is in `k8s/` and uses Kustomize.

### Resources

- `k8s/namespace.yaml` — isolates the application in `finsecure-pay`
- `k8s/configmap.yaml` — supplies host, port, and service-name values
- `k8s/deployment.yaml` — runs two replicas with rolling-update settings
- `k8s/service.yaml` — exposes the deployment with a cloud `LoadBalancer`
- `k8s/verify.sh` — captures deployment, pod, ConfigMap, and Service evidence
- `k8s/recovery-test.sh` — deletes one pod and verifies Kubernetes recreates it

The deployment includes `/health` HTTP readiness and liveness probes. Resource requests and limits are defined for both replicas.

### Deploy to Amazon EKS

Configure credentials and the cluster context first:

```bash
aws configure
aws eks update-kubeconfig --region ap-southeast-1 --name YOUR_EKS_CLUSTER
kubectl get nodes
```

Deploy and verify:

```bash
chmod +x k8s/verify.sh k8s/recovery-test.sh
kubectl apply -k k8s/
kubectl rollout status deployment/finsecure-pay -n finsecure-pay --timeout=5m
kubectl get configmap,pods,deployment,service -n finsecure-pay
```

Capture external access after the AWS load balancer receives an address:

```bash
kubectl get service finsecure-pay -n finsecure-pay -w
EXTERNAL_URL=$(kubectl get service finsecure-pay -n finsecure-pay -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')
curl "http://${EXTERNAL_URL}/health"
```

### Automatic recovery evidence

Run:

```bash
./k8s/recovery-test.sh
```

Capture the pod name before deletion and the replacement pod name afterward:

```bash
kubectl get pods -n finsecure-pay -l app=finsecure-pay -o wide
```

This demonstrates that the Deployment recreates a deleted pod and that the replacement pod becomes Ready.

### Local manifest validation

```bash
kubectl kustomize k8s
```

The AWS deployment requires an IAM principal with EKS and EC2 permissions and an existing or newly created EKS cluster. The current environment does not have permission to list or create EKS clusters, so cloud deployment and live pod evidence must be captured with an authorized AWS account.

## Task 4 — CI/CD Pipeline Automation

The pipeline is defined in `Jenkinsfile`. Its stages are:

1. Checkout
2. Build
3. Test
4. Package
5. Security Checks
6. Container Build
7. Push
8. Deploy
9. Optional parameterized Rollback

### Jenkins configuration

Create a Jenkins Pipeline job connected to the GitHub repository and set the job to use `Jenkinsfile` from SCM.

Configure credentials under Jenkins **Manage Jenkins → Credentials**:

- `dockerhub-creds`: Docker Hub username and password or access token
- `eks-kubeconfig`: the kubeconfig file for the EKS cluster

Enable a GitHub webhook or Jenkins SCM polling to trigger automatically after a source change:

```text
GitHub → Settings → Webhooks → Jenkins webhook URL
```

For polling, configure:

```text
H/2 * * * *
```

### Image and deployment automation

The pipeline builds `muralee84/finsecure-pay:${BUILD_NUMBER}`, pushes it, and updates the Kubernetes Deployment image. Rollout completion is checked with `kubectl rollout status`.

```bash
./scripts/rollout.sh 2.0.1
kubectl rollout history deployment/finsecure-pay -n finsecure-pay
```

Rollback to the previous successful Deployment revision:

```bash
./scripts/rollback.sh finsecure-pay finsecure-pay
kubectl rollout status deployment/finsecure-pay -n finsecure-pay --timeout=5m
```

Or run the Jenkins job with `ENABLE_ROLLBACK=true`.

### Controlled failed-test evidence

Execute the local demonstration script:

```bash
chmod +x scripts/demo_failed_test.sh
./scripts/demo_failed_test.sh
```

The script temporarily adds a failing test and restores `tests/test_app.py` automatically. In Jenkins, this failure stops the pipeline before `Container Build`, `Push`, or `Deploy`.

Capture screenshots of:

- Jenkins console: `Checkout`, `Build`, and `Test` stages
- Jenkins test result with the intentional failure
- A release not appearing in Docker Hub or Kubernetes
- Successful build number and `Container Build`, `Push`, and `Deploy` stages
- `kubectl rollout history` and `kubectl rollout undo` rollback output

## Task 5 — DevSecOps and Security Integration

The Jenkins `Security Checks` stage runs:

- Ruff static analysis and formatting validation
- Bandit Python security analysis
- `pip-audit` dependency vulnerability scanning
- Trivy container image scanning
- A release gate that blocks `HIGH` or `CRITICAL` Trivy findings

### Security reports

```bash
mkdir -p security-reports
./scripts/security_scan.sh
./scripts/security_gate_demo.sh
```

Reports are stored in `security-reports/` and archived by Jenkins:

- `ruff` console output
- `bandit.json`
- `pip-audit.json`
- `trivy-BUILD.json`
- `trivy-summary.json`

A dependency audit identified vulnerable `pytest` and `starlette` versions. The remediation updates `pytest` to `9.0.3` and upgrades FastAPI to `0.165.0`; rerun the audit to demonstrate a clean build.

### Controlled blocked release

```bash
./scripts/security_gate_demo.sh
```

The demo returns exit code `1` and prints:

```text
SECURITY GATE BLOCKED: controlled critical finding 1
```

Capture this Jenkins console output to demonstrate that the security stage prevents later Push and Deploy stages.

### Real container gate

After building and tagging the image:

```bash
chmod +x scripts/container_scan_gate.sh
./scripts/container_scan_gate.sh muralee84/finsecure-pay:2.0.0 2
```

The script creates `security-reports/trivy-2.json` and `security-reports/trivy-summary.json`. It exits nonzero when either HIGH or CRITICAL findings are present.

### Secret management

Jenkins credentials must be configured in the Jenkins credential store, never in `Jenkinsfile` or Git:

- `dockerhub-creds`: Docker Hub username and access token
- `eks-kubeconfig`: kubeconfig Secret file

The pipeline consumes Docker credentials through `withCredentials`, writes the password through stdin, and logs out afterward. Kubernetes credentials are exposed only through the Jenkins temporary kubeconfig file. Do not commit Docker tokens, AWS keys, kubeconfig contents, or passwords.

## Task 6 — Monitoring, Alerting and Logging

### Metrics

The application exposes Prometheus metrics at `GET /metrics`, including:

- `finsecure_requests_total`: HTTP count by method, route, and status
- `finsecure_request_duration_seconds`: HTTP latency histogram
- `finsecure_validation_total`: successful and failed validation count

Run locally:

```bash
uvicorn app:app --host 0.0.0.0 --port 8080
curl http://localhost:8080/metrics
```

The monitoring stack is deployable with the application through `kubectl apply -k k8s/`. It creates:

- Prometheus and Kubernetes pod-discovery configuration
- Alertmanager with alert routing configuration
- Grafana with the Prometheus datasource and **FinSecure Pay Operations** dashboard
- Prometheus rules for no healthy targets and high validation failure rate

Prometheus configuration is maintained in `monitoring/prometheus.yaml`; `k8s/prometheus-config.yaml` provides the Kustomize-deployed copy. Prometheus discovers application pods in `finsecure-pay` by the `app=finsecure-pay` pod label.

### Grafana dashboard

The dashboard is available as `monitoring/grafana-dashboard.json` for manual import. The deployed Kustomization provisions it automatically with live panels for:

- HTTP request rate
- Validation success versus failure
- Request latency p95

### Alert threshold

`monitoring/prometheus-alerts.yaml` contains:

- `FinSecureNoHealthyTargets`: fires when no application target is scrapeable for one minute
- `FinSecureHighValidationFailureRate`: fires when the five-minute failure ratio exceeds 50 percent for two minutes

Deliberately trigger the validation alert:

```bash
kubectl port-forward -n finsecure-pay service/finsecure-pay 8081:80
SERVICE_URL=http://127.0.0.1:8081 ./scripts/trigger_alert.sh
```

Observe pending and firing states in Prometheus, then verify the increased failure metric in Grafana.

### Notifications

Jenkins sends Email Extension notifications for successful and failed builds. Configure Jenkins SMTP in **Manage Jenkins → System** and store the recipient as a Jenkins environment variable or parameter named `CAPSTONE_NOTIFY_EMAIL`. Do not place an email password in source control.

Alertmanager-to-Jenkins webhook configuration is in `monitoring/alertmanager.yaml`. Send a controlled notification event with:

```bash
export ALERTMANAGER_WEBHOOK_URL="YOUR_JENKINS_WEBHOOK_URL"
chmod +x scripts/notify_demo.sh
./scripts/notify_demo.sh
```

Capture the received email or Jenkins webhook event as notification evidence.

### Deploy and access monitoring locally

Deploy or update the complete application and monitoring stack:

```bash
kubectl apply -k k8s/
kubectl rollout status deployment/prometheus -n finsecure-pay --timeout=5m
kubectl rollout status deployment/alertmanager -n finsecure-pay --timeout=5m
kubectl rollout status deployment/grafana -n finsecure-pay --timeout=5m
kubectl get pods,services -n finsecure-pay
```

Forward the monitoring services locally:

```bash
kubectl port-forward -n finsecure-pay service/prometheus 9090:9090
kubectl port-forward -n finsecure-pay service/grafana 3000:3000
kubectl port-forward -n finsecure-pay service/alertmanager 9093:9093
```

Open Prometheus at http://127.0.0.1:9090, Grafana at http://127.0.0.1:3000, and Alertmanager at http://127.0.0.1:9093. Grafana defaults to `admin` / `admin` for this course deployment.

### Application logs and troubleshooting

Use Kubernetes logs to troubleshoot an application pod:

```bash
kubectl get pods -n finsecure-pay
kubectl logs <finsecure-pay-pod> -n finsecure-pay
kubectl logs <finsecure-pay-pod> -n finsecure-pay --previous
kubectl logs -l app=finsecure-pay -n finsecure-pay --tail=200 --timestamps
kubectl describe pod <finsecure-pay-pod> -n finsecure-pay
kubectl get events -n finsecure-pay --sort-by=.metadata.creationTimestamp
```
