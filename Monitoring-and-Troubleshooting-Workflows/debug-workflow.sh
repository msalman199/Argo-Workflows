#!/bin/bash

if [ $# -eq 0 ]; then
    echo "Usage: $0 <workflow-name>"
    echo "Available workflows:"
    argo list -n argo --output name
    exit 1
fi

WORKFLOW_NAME=$1

echo "=== Workflow Debug Information ==="
echo "Workflow Name: $WORKFLOW_NAME"
echo ""

echo "=== Workflow Status ==="
argo get -n argo "$WORKFLOW_NAME"
echo ""

echo "=== Workflow Logs ==="
argo logs -n argo "$WORKFLOW_NAME"
echo ""

echo "=== Related Pods ==="
kubectl get pods -n argo -l workflows.argoproj.io/workflow="$WORKFLOW_NAME"
echo ""

echo "=== Events ==="
kubectl get events -n argo --field-selector involvedObject.name="$WORKFLOW_NAME" --sort-by='.lastTimestamp'
echo ""

echo "=== Resource Usage ==="
kubectl top pods -n argo -l workflows.argoproj.io/workflow="$WORKFLOW_NAME" 2>/dev/null || echo "Metrics server not available"
