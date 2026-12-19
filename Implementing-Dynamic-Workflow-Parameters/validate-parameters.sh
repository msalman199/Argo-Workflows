#!/bin/bash
set -u

NAMESPACE="argo"
PASS_COUNT=0
FAIL_COUNT=0

echo "=== Argo Workflows Parameter Validation Script ==="

# Submits a workflow file with given -p arguments, waits for completion,
# and checks whether the final phase matches the expected phase.
validate_workflow() {
  local workflow_file="$1"
  local description="$2"
  local expected_phase="$3"
  shift 3
  local params=("$@")

  echo ""
  echo "Testing: $description"
  echo "Parameters: ${params[*]}"

  if ! argo submit "$workflow_file" -n "$NAMESPACE" "${params[@]}" > /tmp/submit_output.txt 2>&1; then
    echo "FAIL: could not submit workflow"
    cat /tmp/submit_output.txt
    FAIL_COUNT=$((FAIL_COUNT + 1))
    return
  fi

  local workflow_name
  workflow_name=$(argo list -n "$NAMESPACE" --output name | head -1)
  echo "Submitted: $workflow_name"

  if ! argo wait "$workflow_name" -n "$NAMESPACE" > /tmp/wait_output.txt 2>&1; then
    echo "FAIL: workflow did not complete within timeout"
    cat /tmp/wait_output.txt
    FAIL_COUNT=$((FAIL_COUNT + 1))
    return
  fi

  local status
  status=$(argo get "$workflow_name" -n "$NAMESPACE" -o json | grep -o '"phase":"[^"]*"' | head -1 | cut -d'"' -f4)

  if [ "$status" = "$expected_phase" ]; then
    echo "PASS: workflow phase is '$status' as expected"
    PASS_COUNT=$((PASS_COUNT + 1))
  else
    echo "FAIL: expected phase '$expected_phase' but got '$status'"
    argo logs "$workflow_name" -n "$NAMESPACE" | tail -10
    FAIL_COUNT=$((FAIL_COUNT + 1))
  fi
}

# Test 1: default parameters should succeed
validate_workflow "basic-parameters.yaml" \
  "Basic workflow with default parameters" \
  "Succeeded"

# Test 2: custom message/count should succeed
validate_workflow "basic-parameters.yaml" \
  "Basic workflow with custom count and delay" \
  "Succeeded" \
  -p message="Validation Run" -p count="2" -p delay="1"

# Test 3: conditional workflow, tests enabled, deploy disabled
validate_workflow "conditional-parameters.yaml" \
  "Conditional workflow: tests only" \
  "Succeeded" \
  -p environment="staging" -p run-tests="true" -p deploy-enabled="false"

# Test 4: conditional workflow, full pipeline
validate_workflow "conditional-parameters.yaml" \
  "Conditional workflow: full pipeline" \
  "Succeeded" \
  -p environment="production" -p run-tests="true" -p deploy-enabled="true"

# Test 5: parameter passing workflow with custom service name/version
validate_workflow "parameter-passing.yaml" \
  "Parameter passing workflow with custom service" \
  "Succeeded" \
  -p service-name="auth-service" -p version="3.0.0"

echo ""
echo "=== Validation Summary ==="
echo "Passed: $PASS_COUNT"
echo "Failed: $FAIL_COUNT"

if [ "$FAIL_COUNT" -gt 0 ]; then
  echo "Result: FAILURE - one or more parameter combinations did not behave as expected"
  exit 1
else
  echo "Result: SUCCESS - all parameter combinations behaved as expected"
  exit 0
fi
