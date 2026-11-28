# 10–15 Minute End-to-End Demonstration

## 1. Overview — 1 minute

Show the GitHub repository and explain the business problem and target architecture.

## 2. Application and Tests — 2 minutes

- Show `app.py` and validation rules.
- Run `pytest` and show 5 passing tests.
- Demonstrate a valid request and a controlled invalid request.

## 3. Container — 1 minute

- Show `Dockerfile` and `.dockerignore`.
- Show Docker build/image tags or Docker Hub repository.
- Run the container locally and call `/health` and `/metrics`.

## 4. Kubernetes — 2 minutes

- Show Deployment, two replicas, ConfigMap, Service, probes, and resources.
- Show pods, external address, and `/health`.
- Delete one pod and show its replacement becomes Ready.

## 5. CI/CD — 2 minutes

- Show Jenkinsfile stages and Jenkins credentials.
- Show one successful pipeline and build-number image deployment.
- Optionally introduce a failing test and show deployment stops.
- Show rollout and `kubectl rollout undo` rollback evidence.

## 6. DevSecOps — 2 minutes

- Show Ruff, Bandit, pip-audit, and Trivy stages.
- Show a controlled CRITICAL finding blocking pipeline.
- Show dependency remediation and clean audit/tests.

## 7. Monitoring and Logging — 2 minutes

- Show Grafana metrics dashboard.
- Trigger invalid validation requests.
- Show alert `pending` and `firing` states.
- Show received email or webhook notification.
- Show pod logs and events.

## 8. AI and Lessons — 1–2 minutes

- Explain the anomaly/incident-triage AI use case.
- Explain required inputs, advisory governance, benefits, risks, and integration.
- Summarize lessons learned and future improvements.
