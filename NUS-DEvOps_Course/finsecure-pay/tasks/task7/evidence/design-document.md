# FinSecure Pay — Capstone Design Document

## 1. Executive Summary

FinSecure Pay is a cloud-native Python/FastAPI transaction-validation service designed for repeatable build, test, security, deployment, observation, and recovery workflows. The system uses GitHub for source control, Jenkins for CI/CD, Docker for image packaging, Amazon EKS for managed orchestration, Prometheus/Grafana for monitoring, Alertmanager/Jenkins Email Extension for notifications, and Trivy, Ruff, Bandit, and pip-audit for DevSecOps.

## 2. Architecture and Data Flow

A developer commits source changes to GitHub. A Jenkins webhook or SCM poll triggers the Jenkins pipeline. Jenkins checks out, builds a virtual environment, runs pytest, creates an artifact, executes static/dependency scans, builds a Docker image, scans it with Trivy, pushes an approved image to Docker Hub, and performs a rolling deployment to EKS. The EKS LoadBalancer exposes the API. Prometheus scrapes `/metrics`; Grafana presents request and validation metrics; Alertmanager routes critical/warning alerts to Jenkins or email. Kubernetes logs provide troubleshooting data.

All configuration is separated through Kubernetes ConfigMaps. Docker Hub credentials, kubeconfig, SMTP settings, notification recipients, and AWS access are stored in Jenkins credentials, Kubernetes Secrets, or managed cloud credentials—not in Git.

## 3. Major Tool Choices

- **Python/FastAPI:** lightweight API framework with automatic request parsing and OpenAPI documentation.
- **pytest:** simple unit testing integrated with JUnit-compatible reporting.
- **Docker:** reproducible application packaging and immutable versioned releases.
- **Amazon EKS:** managed Kubernetes control plane for replication, rollout, probes, and automatic pod recreation.
- **Jenkins:** explicit pipeline stages, controlled credentials, test gates, and rollback automation.
- **Trivy/Ruff/Bandit/pip-audit:** complementary source, dependency, and container security coverage.
- **Prometheus/Grafana/Alertmanager:** application and infrastructure visibility with threshold-based alerts.

## 4. Security Design

The pipeline must pass tests and security checks before a Docker image is pushed or deployed. HIGH or CRITICAL Trivy findings block release. Jenkins credentials use secret types and temporary files. The Kubernetes container runs as a non-root user, has resource limits, and uses ConfigMaps for non-sensitive configuration. Network exposure is restricted to the Service/Ingress layer, and a production implementation should add TLS, network policies, least-privilege IAM, Kubernetes Secrets or AWS Secrets Manager, and image signature verification.

## 5. Recovery and Availability

The Deployment runs two replicas with `maxUnavailable: 0` and `maxSurge: 1`, so rolling updates retain availability. Readiness prevents unhealthy pods receiving traffic; liveness restarts failed containers. Kubernetes recreates deleted pods. Jenkins deploys immutable build-number tags and supports `kubectl rollout undo` to the previous ReplicaSet. Docker Hub is configured with version and latest tags, allowing known-good rollback images.

## 6. Practical AI Use Case: Anomaly Detection and Incident Triage

**Problem:** Operational teams may miss slow increases in validation failures, latency, restarts, or pod health changes during a release. Rule-only thresholds help but can miss correlated symptoms.

**Why AI is appropriate:** Historical metrics and logs contain combinations and trends that are difficult to encode with one threshold. A bounded anomaly model can rank unusual time windows and explain likely correlated signals for operator review.

**Required inputs:** Prometheus request rate, request latency, validation success/failure counters, pod restart count, CPU/memory, Kubernetes events, HTTP 5xx rates, deployment revisions, and application log timestamps. Inputs should be redacted and limited to the incident window.

**Benefits:** Earlier warning, faster release correlation, reduced alert fatigue, and a concise incident summary for responders.

**Limitations and governance:** False positives, data drift, model hallucination, privacy risks, and dependence on quality telemetry. The model must be advisory: no automatic rollback or production action without policy-based approval. Every recommendation should show source metrics and retain an audit trail. Human operators remain responsible.

**Integration:** Prometheus/Alertmanager sends incident context to an offline or retrained model or LLM summarizer. The capability posts a short evidence-backed summary to Jenkins or a ticketing channel and provides a recommendation such as `review recent rollout`, `inspect pod logs`, or `consider rollback`. The existing threshold alert remains the authoritative gate.

## 7. Evidence and Demonstration Plan

A 10–15 minute demo should cover source and tests, Docker build/health check and registry, Kubernetes replicas/recovery/external access, Jenkins successful and failed-test runs, security blocking and remediation, Grafana/Alertmanager, email/webhook notification, logs, rollout, and rollback.

## 8. Lessons Learned and Future Improvements

Lessons include the value of immutable versions, probes, separate secrets, and security gates before deployment. Future improvements include Helm, GitOps with Argo CD, service mesh/network policies, managed secrets, SonarCloud, SAST/SCA SBOM signing, centralized ELK/OpenSearch logging, horizontal pod autoscaling, full EKS permissions, TLS, and a governed AI incident-triage assistant.
