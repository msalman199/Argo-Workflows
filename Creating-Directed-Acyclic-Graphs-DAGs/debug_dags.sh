#!/bin/bash
set -u

DAGS_DIR=~/airflow/dags
DAG_ID=${1:-data_processing_pipeline}

echo "DAG Debugging Utility"
echo "======================"
echo ""

check_dag_syntax() {
    local dag_file=$1
    echo "Checking syntax: $dag_file"
    python3 -m py_compile "$dag_file"
    if [ $? -eq 0 ]; then
        echo "  Result: OK"
    else
        echo "  Result: SYNTAX ERROR"
    fi
}

check_dependencies() {
    echo "Checking Python dependencies:"
    for package in pandas; do
        python3 -c "import $package" 2>/dev/null \
            && echo "  OK: $package" \
            || echo "  MISSING: $package"
    done
}

check_permissions() {
    echo "Checking directory permissions:"
    for dir in "$DAGS_DIR" ~/airflow/data ~/airflow/logs; do
        if [ -d "$dir" ]; then
            echo "  OK: $dir exists ($(stat -c '%A' "$dir"))"
        else
            echo "  MISSING: $dir"
        fi
    done
}

check_airflow_config() {
    echo "Airflow configuration:"
    echo "  AIRFLOW_HOME: ${AIRFLOW_HOME:-not set}"
    echo "  dags_folder: $(airflow config get-value core dags_folder 2>/dev/null || echo 'unavailable')"
    echo "  executor: $(airflow config get-value core executor 2>/dev/null || echo 'unavailable')"
}

test_dag_run() {
    local dag_id=$1
    echo "Test-running DAG: $dag_id (logical date 2024-01-01)"
    airflow dags test "$dag_id" 2024-01-01 > /tmp/dag_test_output.log 2>&1
    local status=$?
    if [ $status -eq 0 ]; then
        echo "  Result: DAG completed without a fatal error (exit code 0)"
    else
        echo "  Result: DAG run reported errors (exit code $status)"
        echo "  Last 10 log lines:"
        tail -10 /tmp/dag_test_output.log
    fi
}

echo "Step 1: Dependency check"
check_dependencies
echo ""

echo "Step 2: Permission check"
check_permissions
echo ""

echo "Step 3: Airflow configuration check"
check_airflow_config
echo ""

echo "Step 4: Syntax check for all DAG files"
for dag_file in "$DAGS_DIR"/*.py; do
    [ -f "$dag_file" ] && check_dag_syntax "$dag_file"
done
echo ""

echo "Step 5: Functional test run"
test_dag_run "$DAG_ID"
echo ""

echo "Debugging complete."
