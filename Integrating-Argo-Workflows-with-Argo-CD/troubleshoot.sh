#!/bin/bash

echo "=== Troubleshooting Argo CD and Workflows Integration ==="

echo -e "\n1. Checking Argo CD Server Status:"
kubectl get pods -n argocd -l app.kubernetes.io/name=argocd-server
kubectl logs -n argocd deployment/argocd-server --tail=10

echo -e "\n2. Checking Workflow Controller Status:"
kubectl get pods -n argo -l app=workflow-controller
kubectl logs -n argo deployment/workflow-controller --tail=10

echo -e "\n3. Checking Service Accounts and RBAC:"
kubectl get serviceaccount workflow-executor -n argo
kubectl get serviceaccount workflow-trigger -n default

echo -e "\n4. Checking Application Sync Status:"
argocd app get sample-app --output json | grep -E '"phase"|"message"'

echo -e "\n5. Checking Recent Workflow Executions:"
argo list -n argo --output wide

echo -e "\n6. Network Connectivity Test:"
kubectl run test-pod --image=curlimages/curl --rm -it --restart=Never -- curl -I http://sample-app-service.default.svc.cluster.local:80

echo -e "\n=== Common Solutions ==="
echo "- If Argo CD sync fails: Check repository URL and path"
echo "- If workflows don't trigger: Verify service account permissions"
echo "- If pods can't communicate: Check network policies and DNS"
echo "- If workflows fail: Check resource limits and image availability"
