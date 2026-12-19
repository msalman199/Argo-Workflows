#!/bin/bash

echo "Testing RBAC policies..."

# Test workflow-viewer permissions (should fail to create)
echo "Testing viewer permissions (should fail):"
kubectl auth can-i create workflows --as=system:serviceaccount:workflow-security:workflow-viewer -n workflow-security

# Test workflow-user permissions (should succeed for create, fail for delete)
echo "Testing user permissions:"
kubectl auth can-i create workflows --as=system:serviceaccount:workflow-security:workflow-user -n workflow-security
kubectl auth can-i delete workflows --as=system:serviceaccount:workflow-security:workflow-user -n workflow-security

# Test workflow-admin permissions (should succeed for all)
echo "Testing admin permissions:"
kubectl auth can-i create workflows --as=system:serviceaccount:workflow-security:workflow-admin -n workflow-security
kubectl auth can-i delete workflows --as=system:serviceaccount:workflow-security:workflow-admin -n workflow-security

echo "RBAC validation completed"
