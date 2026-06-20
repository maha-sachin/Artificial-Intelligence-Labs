# Hands-On Today: #K8s Resource Management & The Running Pod Trap

## What I learned

Today I spent time in the lab diving into Kubernetes resource requests and limits for CPU and memory, and the biggest result was understanding the difference between "what the scheduler uses" and "what the API server allows."

### Key lesson: running Pods are immutable

A standalone Pod is effectively locked once it reaches the `Running` state. The API server only permits live edits to a very small set of fields:

- `spec.containers[*].image`
- `spec.initContainers[*].image`
- `spec.activeDeadlineSeconds`
- `spec.tolerations`

That means you cannot live-edit resource `requests` or `limits` on a running standalone Pod.

## Example: standalone Pod with requests and limits

Use this manifest to create a simple test Pod and observe its resource settings:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: webapp-standalone
  labels:
    app: webapp
spec:
  containers:
    - name: webapp
      image: nginx:stable
      resources:
        requests:
          cpu: "100m"
          memory: "128Mi"
        limits:
          cpu: "250m"
          memory: "256Mi"
      ports:
        - containerPort: 80
```

Create it with:

```bash
kubectl apply -f k8s/basics/resource-requests-limits-pod.yaml
```

Then inspect the running Pod:

```bash
kubectl get pod webapp-standalone -o yaml
kubectl top pod webapp-standalone
```

## The live-edit trap

If you try to update the running Pod's resource limits directly, Kubernetes will reject it. For example:

```bash
kubectl edit pod webapp-standalone
```

If you change `resources.limits.memory` and save, the API server will deny the change. That is the running Pod trap.

## Workaround A: temporary file method

1. Run `kubectl edit pod webapp-standalone`
2. Change the values
3. Save and let kubectl fail
4. kubectl usually writes a temp file like `/tmp/kubectl-edit-xxxx.yaml`
5. Delete the old Pod and recreate the edited manifest:

```bash
kubectl delete pod webapp-standalone
kubectl create -f /tmp/kubectl-edit-xxxx.yaml
```

## Workaround B: export, edit, recreate

This is the cleaner approach for a standalone Pod:

```bash
kubectl get pod webapp-standalone -o yaml > webapp-standalone.yaml
# edit webapp-standalone.yaml and update the resource limits
kubectl delete pod webapp-standalone
kubectl create -f webapp-standalone.yaml
```

## The elegant way: use a Deployment

For managed workloads, use a Deployment. The Pod template lives under the Deployment spec, so changing resource limits there is allowed and triggers a rolling update.

Example deployment manifest:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: webapp-deployment
  labels:
    app: webapp
spec:
  replicas: 2
  selector:
    matchLabels:
      app: webapp
  template:
    metadata:
      labels:
        app: webapp
    spec:
      containers:
        - name: webapp
          image: nginx:stable
          resources:
            requests:
              cpu: "150m"
              memory: "192Mi"
            limits:
              cpu: "300m"
              memory: "384Mi"
          ports:
            - containerPort: 80
```

````

Update the Deployment live:

```bash
kubectl apply -f k8s/basics/resource-requests-limits-deployment.yaml
kubectl edit deployment webapp-deployment
````

The deployment controller will roll out the new Pod template, terminate old pods, and start new ones.

## Why this matters

- `requests` influence scheduling decisions.
- `limits` enforce runtime cgroup caps.
- A running standalone Pod is immutable for most spec changes.
- Deployments are the safer pattern for updates.

## Quick commands

```bash
kubectl apply -f k8s/basics/resource-requests-limits-pod.yaml
kubectl apply -f k8s/basics/resource-requests-limits-deployment.yaml
kubectl describe pod webapp-standalone
kubectl describe deployment webapp-deployment
kubectl top pod -l app=webapp
```

## Takeaway

The main takeaway is not just how to write `resources.requests` and `resources.limits`, but that a live standalone Pod is not the place to make those edits. Use a Deployment whenever you want sane rolling updates and live management.
