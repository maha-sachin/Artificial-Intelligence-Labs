# DaemonSet Exercise: fluentd-elasticsearch

## Goal
Create and manage a `DaemonSet` in the `kube-system` namespace that deploys `fluentd-elasticsearch` to every node.

## Manifest
Use this manifest as the starting point:

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: elasticsearch
  namespace: kube-system
  labels:
    app: elasticsearch
spec:
  selector:
    matchLabels:
      app: elasticsearch
  template:
    metadata:
      labels:
        app: elasticsearch
    spec:
      containers:
      - name: fluentd-elasticsearch
        image: registry.k8s.io/fluentd-elasticsearch:1.20
        resources:
          requests:
            cpu: "100m"
            memory: "256Mi"
          limits:
            cpu: "250m"
            memory: "512Mi"
```

## Exercises
1. Apply the DaemonSet:
   ```bash
   kubectl apply -f k8s/scheduler/elasticsearch-daemonset.yaml
   ```
2. Verify all nodes have a pod:
   ```bash
   kubectl get daemonset elasticsearch -n kube-system
   ```
3. Inspect one of the DaemonSet pods:
   ```bash
   kubectl get pods -n kube-system -l app=elasticsearch
   kubectl describe pod <pod-name> -n kube-system
   ```
4. Check resource assignment:
   ```bash
   kubectl get pod <pod-name> -n kube-system -o yaml | grep -A5 "resources:"
   kubectl top pod <pod-name> -n kube-system
   ```
5. Update the resource limits for the DaemonSet and apply again.

## Notes
- A `DaemonSet` ensures one pod runs on each node.
- `requests` affect scheduling and resource accounting.
- `limits` prevent a container from using too much CPU/memory.
- In this exercise we use the `kube-system` namespace because logging and cluster agent workloads typically run there.
