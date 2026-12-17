#!/bin/bash

echo "=== Argo CD Applications ==="
argocd app list

echo -e "\n=== Argo Workflows ==="
argo list -n argo

echo -e "\n=== Application Pods ==="
kubectl get pods -n default -l app=sample-app

echo -e "\n=== Recent Events ==="
kubectl get events --sort-by=.metadata.creationTimestamp -n default | tail -10

echo -e "\n=== Workflow Controller Logs (last 20 lines) ==="
kubectl logs -n argo deployment/workflow-controller --tail=20

echo -e "\n=== Argo CD Server Status ==="
kubectl get pods -n argocd -l app.kubernetes.io/name=argocd-server
