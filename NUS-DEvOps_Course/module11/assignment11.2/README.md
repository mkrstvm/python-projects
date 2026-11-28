# Secure Notification Engine

This assignment deploys a Kubernetes stack with:
- a Secret for the SMTP password
- a ConfigMap for the mail server configuration
- a Deployment using BusyBox
- a Service exposing the deployment internally on port 80

## Commands to run

```bash
kubectl apply -f notif-stack.yaml
kubectl get deployment notif-engine
kubectl get pods -l app=notif-engine
kubectl logs deploy/notif-engine
kubectl get svc notif-service
```
