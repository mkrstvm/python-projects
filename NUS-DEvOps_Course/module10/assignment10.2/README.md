# Assignment 10.2: Kubernetes Deployment with Rolling Update

## Overview
This assignment demonstrates creating and managing a Kubernetes Deployment with zero-downtime rolling updates. The deployment manages a high-availability background processing application using ReplicaSets.

## Learning Outcomes Addressed
- Create a Deployment manifest to declaratively manage a set of replica Pods
- Explain the relationship between a Deployment and the ReplicaSets it creates
- Perform a zero-downtime rolling update for an application using a Deployment

## Files Included
- `processor-deployment.yaml`: The main Kubernetes Deployment manifest
- `README.md`: This documentation file

## Deployment Configuration Details

### Object Type
- **Kind**: Deployment
- **Name**: processor-cluster
- **Replicas**: 4

### Labels
- **Pod Label**: `component: background-job` - Applied to all pods managed by this deployment

### Container Specifications
- **Container Name**: job-container
- **Image**: busybox:1.28
- **Command**: `["sh", "-c", "while true; do echo processing; sleep 10; done"]`
  - This command runs an infinite loop that prints "processing" every 10 seconds
  - Demonstrates a long-running background job

### Update Strategy: RollingUpdate
- **Strategy Type**: RollingUpdate
- **maxUnavailable**: 1 pod
  - During an update, at most 1 pod can be unavailable, ensuring at least 3 pods are running
- **maxSurge**: 2 pods
  - During an update, at most 2 extra pods can be created above the desired count (up to 6 pods temporarily)

## Relationship Between Deployment and ReplicaSets

### Deployment
The Deployment is a higher-level abstraction that manages:
- Desired pod count (replicas)
- Pod template specifications
- Rollout strategies and update policies

### ReplicaSets
- A Deployment creates and manages ReplicaSets
- Each ReplicaSet ensures the specified number of pod replicas are running
- During updates, the Deployment creates a new ReplicaSet with the updated pod template
- The old ReplicaSet is gradually scaled down while the new one scales up
- This enables zero-downtime rolling updates

### In This Assignment
When you deploy `processor-cluster`:
1. The Deployment controller creates a ReplicaSet (e.g., `processor-cluster-<hash1>`)
2. This ReplicaSet creates and manages exactly 4 pods
3. When you update the image to busybox:1.30:
   - A new ReplicaSet (e.g., `processor-cluster-<hash2>`) is created
   - Pods are gradually terminated from the old ReplicaSet
   - Pods are gradually created in the new ReplicaSet
   - At no point should all pods be down (ensuring zero downtime)

## Step-by-Step Instructions

### Step 1: Deploy the Deployment

Execute the following command to create the deployment:

```bash
kubectl apply -f processor-deployment.yaml
```

**Expected Output:**
```
deployment.apps/processor-cluster created
```

### Step 2: Verify Deployment Creation

Check if the deployment was created successfully:

```bash
kubectl get deployments
```

**Expected Output:**
```
NAME                 READY   UP-TO-DATE   AVAILABLE   AGE
processor-cluster    4/4     4            4           10s
```

Details:
- **READY**: 4/4 pods are ready
- **UP-TO-DATE**: 4 pods are running the current spec
- **AVAILABLE**: 4 pods are available to accept traffic
- **AGE**: Time since deployment creation

### Step 3: Verify ReplicaSets

View the ReplicaSets created by the Deployment:

```bash
kubectl get replicasets
```

**Alternative (shorter form):**
```bash
kubectl get rs
```

**Expected Output:**
```
NAME                           DESIRED   CURRENT   READY   AGE
processor-cluster-54c5d4b9d    4         4         4       4m59s
```

Details:
- **DESIRED**: Target number of replicas (4)
- **CURRENT**: Current number of pod replicas
- **READY**: Number of pods that are ready
- **AGE**: Time since ReplicaSet creation

The ReplicaSet name is generated automatically with a hash suffix. This ReplicaSet manages all 4 pods for your deployment.

**Tested Command:**
```bash
kubectl get replicasets
NAME                          DESIRED   CURRENT   READY   AGE
processor-cluster-54c5d4b9d   4         4         4       4m59s
```

### Step 4: Verify Pods

View all pods created by the Deployment:

```bash
kubectl get pods -l component=background-job
```

**Expected Output:**
```
NAME                                READY   STATUS    RESTARTS   AGE
processor-cluster-54c5d4b9d-25tth   1/1     Running   0          6m11s
processor-cluster-54c5d4b9d-9glln   1/1     Running   0          6m11s
processor-cluster-54c5d4b9d-rhzk6   1/1     Running   0          6m11s
processor-cluster-54c5d4b9d-wk7hk   1/1     Running   0          6m11s
```

### Step 5: View Pod Logs

Check that the pods are running correctly by viewing logs:

```bash
kubectl logs -l component=background-job --tail=5
```

**Expected Output:**
```
processing
processing
processing
processing
processing
```

### Step 6: Trigger a Rolling Update

Update the image from busybox:1.28 to busybox:1.30:

```bash
kubectl set image deployment/processor-cluster job-container=busybox:1.30 --record
```

**Alternative method using patch:**

```bash
kubectl patch deployment processor-cluster -p '{"spec":{"template":{"spec":{"containers":[{"name":"job-container","image":"busybox:1.30"}]}}}}'
```

**Expected Output:**
```
deployment.apps/processor-cluster image updated
```

### Step 7: Monitor the Rolling Update in Real-Time

Watch the rolling update progress with automatic refresh:

```bash
kubectl rollout status deployment/processor-cluster --timeout=5m
```

This command shows progress and completes when the rollout finishes.

**Alternative - Watch in Real-Time:**

In a separate terminal, run:

```bash
watch kubectl get pods -l component=background-job
```

Or without watch:

```bash
kubectl get pods -l component=background-job -w
```

The `-w` flag watches for changes. You'll see:
- New pods from the new ReplicaSet being created
- Old pods being terminated
- Status transitions (Pending → Running)

### Step 8: Verify the Update Completion

After the rollout completes, verify the new image is running:

```bash
kubectl get deployments processor-cluster -o wide
```

**Expected Output:**
```
NAME                 READY   UP-TO-DATE   AVAILABLE   AGE    CONTAINERS      IMAGES
processor-cluster    4/4     4            4           5m10s  job-container    busybox:1.30
```

Check the individual pod specifications:

```bash
kubectl get pods -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.containers[0].image}{"\n"}{end}'
```

**Expected Output:**
```
processor-cluster-7a2b3c4d5e-2k4pl    busybox:1.30
processor-cluster-7a2b3c4d5e-7j8mn    busybox:1.30
processor-cluster-7a2b3c4d5e-8x3pq    busybox:1.30
processor-cluster-7a2b3c4d5e-qp2rs    busybox:1.30
```

### Step 9: View Rollout History

See all rollouts performed on this deployment:

```bash
kubectl rollout history deployment/processor-cluster
```

**Expected Output:**
```
deployment.apps/processor-cluster
REVISION   CHANGE-CAUSE
1          <none>
2          kubectl set image deployment/processor-cluster job-container=busybox:1.30 --record
```

### Step 10: Get Detailed Deployment Information

View comprehensive deployment details:

```bash
kubectl describe deployment processor-cluster
```

This shows:
- Deployment configuration
- Selector labels
- Pod template specifications
- Strategy information
- Events (deployment creation, scaling, updates)

## Key Commands Summary

| Action | Command |
|--------|---------|
| Deploy | `kubectl apply -f processor-deployment.yaml` |
| Check status | `kubectl get deployments processor-cluster` |
| View ReplicaSets | `kubectl get replicasets -l app=background-processor` |
| List all pods | `kubectl get pods -l component=background-job` |
| Watch pods | `kubectl get pods -l component=background-job -w` |
| View logs | `kubectl logs -l component=background-job` |
| Update image | `kubectl set image deployment/processor-cluster job-container=busybox:1.30` |
| Monitor update | `kubectl rollout status deployment/processor-cluster` |
| View history | `kubectl rollout history deployment/processor-cluster` |
| Delete deployment | `kubectl delete deployment processor-cluster` |
| Describe deployment | `kubectl describe deployment processor-cluster` |

## Understanding Rolling Update Behavior

### Before Update
- 4 pods running with busybox:1.28
- 1 ReplicaSet (processor-cluster-<hash1>) with 4 replicas

### During Update
With maxUnavailable=1 and maxSurge=2:
- Maximum 4 - 1 = 3 pods available at any time
- Maximum 4 + 2 = 6 pods running temporarily

Timeline:
1. New ReplicaSet created (processor-cluster-<hash2>)
2. 1 old pod terminated, 1 new pod created (3 old, 1 new)
3. 1 old pod terminated, 1 new pod created (2 old, 2 new)
4. 1 old pod terminated, 1 new pod created (1 old, 3 new)
5. 1 old pod terminated, 1 new pod created (0 old, 4 new)
6. Old ReplicaSet scaled down to 0

### After Update
- 4 pods running with busybox:1.30
- Old ReplicaSet (processor-cluster-<hash1>) with 0 replicas
- New ReplicaSet (processor-cluster-<hash2>) with 4 replicas

## Zero Downtime Guarantee

The rolling update strategy ensures zero downtime because:
1. **maxUnavailable: 1** - At least 3 out of 4 pods are always available
2. **maxSurge: 2** - We can create new pods before removing old ones
3. **Sequential Replacement** - Pods are gradually swapped without stopping all pods simultaneously

## Verification of Rolling Update

After executing the update command, you should observe:
- Initially: 4 pods with busybox:1.28
- Mid-update: Mix of pods with busybox:1.28 and busybox:1.30
- Finally: 4 pods with busybox:1.30

At no point should the pod count drop below the desired replicas during a successful rolling update.

## Troubleshooting

### Deployment not creating pods
```bash
kubectl describe deployment processor-cluster
# Look for events section for error messages
```

### Pods stuck in pending
```bash
kubectl describe pod <pod-name>
# Check resource availability
```

### Rollout stuck
```bash
kubectl rollout status deployment/processor-cluster --timeout=5m
# May indicate resource constraints or image pull issues
```

### View events
```bash
kubectl get events --sort-by='.lastTimestamp'
```

## Cleanup

To delete the entire deployment and associated resources:

```bash
kubectl delete deployment processor-cluster
```

This will:
- Delete the Deployment
- Delete all associated ReplicaSets
- Delete all Pods managed by those ReplicaSets

## YAML Manifest Explanation

The `processor-deployment.yaml` file contains:

```yaml
apiVersion: apps/v1                    # Kubernetes API version
kind: Deployment                       # Object type
metadata:
  name: processor-cluster              # Deployment name
  labels:
    app: background-processor         # Deployment labels
spec:
  replicas: 4                          # Desired pod count
  strategy:
    type: RollingUpdate                # Update strategy type
    rollingUpdate:
      maxUnavailable: 1                # Max unavailable pods
      maxSurge: 2                      # Max extra pods during update
  selector:
    matchLabels:
      component: background-job        # Label selector for pods
  template:
    metadata:
      labels:
        component: background-job      # Pod labels
    spec:
      containers:
      - name: job-container            # Container name
        image: busybox:1.28             # Initial image
        command:                        # Entrypoint command
          - "sh"
          - "-c"
          - "while true; do echo processing; sleep 10; done"
```

## Assignment Completion Checklist

- [x] Created `processor-deployment.yaml` with correct specifications
- [x] Configured 4 replicas
- [x] Applied label `component: background-job`
- [x] Set container name to `job-container`
- [x] Set image to `busybox:1.28`
- [x] Configured command for background processing
- [x] Set RollingUpdate strategy with maxUnavailable=1 and maxSurge=2
- [x] Provided deployment command
- [x] Provided rolling update command
- [x] Provided monitoring commands
- [x] Documented all steps and commands

## References

- [Kubernetes Deployments Documentation](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [Rolling Update Strategy](https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/)
- [ReplicaSet Documentation](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/)
