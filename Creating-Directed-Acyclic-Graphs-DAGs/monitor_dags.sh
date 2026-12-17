#!/bin/bash
set -u

DAG_ID=${1:-data_processing_pipeline}
DATA_DIR=~/airflow/data

echo "DAG Execution Monitoring Report"
echo "================================"
echo "DAG: $DAG_ID"
echo "Timestamp: $(date)"
echo ""

echo "Registered tasks:"
airflow tasks list "$DAG_ID" 2>/dev/null
echo ""

echo "Output artifacts in $DATA_DIR:"
if [ -d "$DATA_DIR" ]; then
    ls -la "$DATA_DIR"
else
    echo "Data directory not found: $DATA_DIR"
fi
echo ""

echo "Validation summary:"
if [ -f "$DATA_DIR/validation_results.txt" ]; then
    cat "$DATA_DIR/validation_results.txt"
else
    echo "No validation results found. Run the DAG first."
fi
echo ""

echo "Final report:"
if [ -f "$DATA_DIR/final_report.txt" ]; then
    cat "$DATA_DIR/final_report.txt"
else
    echo "No final report found. Run the DAG first."
fi
