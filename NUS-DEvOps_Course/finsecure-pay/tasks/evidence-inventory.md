# Evidence Inventory

**Repository:** https://github.com/mkrstvm/python-projects

**Project path:** https://github.com/mkrstvm/python-projects/tree/main/NUS-DEvOps_Course/finsecure-pay

## Task 1 — Application Development and Version Control

- `task1/evidence/unit-tests.png` — passing unit-test visual summary
- `task1/evidence/unit-tests.txt` — pytest console log
- `task1/evidence/git-history.png` — Git history visual summary
- `task1/evidence/git-history.txt` — Git commit log

## Task 2 — Containerisation

- `task2/evidence/container-status.png` — Docker status visual summary
- `task2/evidence/docker-info.txt` — actual Docker engine status and limitation
- Implementation: `task2/container/Dockerfile` and `.dockerignore`

Live Docker build, registry push, and container screenshots remain pending Docker Desktop engine recovery.

## Task 3 — Kubernetes and Cloud Deployment

- `task3/evidence/kubernetes-status.png` — manifest and deployment visual summary
- `task3/evidence/aws-permission.png` — AWS authorization limitation summary
- `task3/evidence/rendered-manifests.txt` — complete rendered Kubernetes YAML
- `task3/evidence/aws-eks-status.txt` — actual AWS EKS authorization result
- Implementation: `task3/manifests/`

Live external access and pod recreation screenshots remain pending an authorized EKS cluster.

## Task 4 — CI/CD Pipeline Automation

- `task4/evidence/controlled-failed-test.png` — controlled pipeline-failure visual summary
- `task4/evidence/controlled-failed-test.txt` — failing pytest console log and exit code
- Implementation: `task4/pipeline/Jenkinsfile` and rollout/rollback scripts

Live Jenkins and successful rollout screenshots remain pending Jenkins and EKS deployment availability.

## Task 5 — DevSecOps and Security Integration

- `task5/evidence/security-results.png` — security validation visual summary
- `task5/evidence/ruff.txt` — Ruff static-analysis output
- `task5/evidence/pip-audit.json` — dependency audit report with no known vulnerabilities
- `task5/evidence/controlled-security-block.txt` — controlled CRITICAL gate block and exit code
- `task5/evidence/security-reports/bandit.json` — Bandit report
- Implementation: `task5/security/`

## Task 6 — Monitoring, Alerting and Logging

- `task6/evidence/metrics-results.png` — metrics runtime visual summary
- `task6/evidence/metrics-runtime.txt` — `/health`, invalid validation, `/metrics`, and live Kubernetes monitoring runtime evidence
- Implementation: `task6/monitoring/`

Live Grafana, Prometheus, and controlled-alert infrastructure is deployed. Screenshot capture remains optional evidence for Prometheus alert state and Grafana notification panels.

## Task 7 — Documentation and Submission

- `task7/evidence/submission-status.png` — presentation package visual summary
- `task7/evidence/FinSecure-Pay-Capstone-Tasks-1-7.pptx` — final 10-slide presentation
- `task7/evidence/design-document.md`
- `task7/evidence/architecture.mmd`
- `task7/evidence/demo-script.md`
- `task7/evidence/presentation-outline.md`
- `task7/evidence/lessons-learned.md`
