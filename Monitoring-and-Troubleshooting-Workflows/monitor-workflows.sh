#!/bin/bash

echo "=== Argo Workflows Monitoring Dashboard ==="
echo "Timestamp: $(date)"
echo ""

echo "=== Workflow Summary ==="
echo "Total workflows: $(argo list -n argo --output name | wc -l)"
echo "Running: $(argo list -n argo | grep -c Running || echo 0)"
echo "Succeeded: $(argo list -n argo | grep -c Succeeded || echo 0)"
echo "Failed: $(argo list -n argo | grep -c Failed || echo 0)"
echo ""

echo "=== Recent Workflows ==="
argo list -n argo | head -10
echo ""

echo "=== Controller and Server Health ==="
kubectl get pods -n argo
