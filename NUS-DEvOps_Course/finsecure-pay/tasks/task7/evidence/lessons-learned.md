# Lessons Learned and Future Improvements

## Lessons Learned

- Immutable build-number image tags make releases easier to verify and roll back.
- Readiness and liveness probes prevent unhealthy pods from serving traffic or remain uncorrected.
- Security gates must occur before Docker push and EKS deployment.
- Credentials must be managed outside source control and supplied only during pipeline execution.
- Meaningful metrics and centralized logs are necessary for operational troubleshooting.
- Kubernetes replica and rollout settings provide application recovery and availability.

## Future Improvements

- Implement Helm or GitOps so EKS state is managed declaratively.
- Add a production-grade HTTPS Ingress and TLS certificates.
- Use AWS Secrets Manager or an external-secrets controller.
- Add network policies, pod security standards, image signing, SBOM generation, and least-privilege IAM.
- Add Horizontal Pod Autoscaler and cluster autoscaling.
- Centralize logs in OpenSearch/ELK or CloudWatch Logs.
- Integrate SonarCloud and OWASP/Snyk dependency management as policy gates.
- Add a governed AI incident assistant with redaction and human approval.
