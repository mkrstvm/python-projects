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
