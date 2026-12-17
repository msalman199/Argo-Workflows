from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator
import pandas as pd
import random
import os

DATA_DIR = os.path.expanduser("~/airflow/data")

default_args = {
    "owner": "data_team",
    "depends_on_past": False,
    "start_date": datetime(2024, 1, 1),
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "data_processing_pipeline",
    default_args=default_args,
    description="A data processing pipeline demonstrating parallel task execution",
    schedule_interval=None,
    catchup=False,
    tags=["data", "processing", "parallel"],
)


def generate_sample_data(**context):
    random.seed(42)
    os.makedirs(DATA_DIR, exist_ok=True)
    data = {
        "id": range(1, 501),
        "name": [f"user_{i}" for i in range(1, 501)],
        "age": [random.randint(18, 80) for _ in range(500)],
        "salary": [random.randint(30000, 150000) for _ in range(500)],
        "department": [random.choice(["IT", "HR", "Finance", "Marketing"]) for _ in range(500)],
    }
    df = pd.DataFrame(data)
    df.to_csv(os.path.join(DATA_DIR, "raw_data.csv"), index=False)
    print(f"Generated {len(df)} records")


def validate_data(**context):
    df = pd.read_csv(os.path.join(DATA_DIR, "raw_data.csv"))
    results = {
        "total_records": len(df),
        "null_values": int(df.isnull().sum().sum()),
        "duplicate_records": int(df.duplicated().sum()),
        "age_range_valid": bool(((df["age"] >= 18) & (df["age"] <= 80)).all()),
    }
    with open(os.path.join(DATA_DIR, "validation_results.txt"), "w") as f:
        for key, value in results.items():
            f.write(f"{key}: {value}\n")
    print(f"Validation results: {results}")
    if results["null_values"] > 0 or results["duplicate_records"] > 0:
        raise ValueError("Data validation failed: nulls or duplicates detected")


def process_demographics(**context):
    df = pd.read_csv(os.path.join(DATA_DIR, "raw_data.csv"))
    avg_age = df["age"].mean()
    pd.DataFrame(
        [{"metric": "average_age", "value": avg_age}, {"metric": "total_employees", "value": len(df)}]
    ).to_csv(os.path.join(DATA_DIR, "demographics.csv"), index=False)
    print(f"Demographics processed: average age {avg_age:.2f}")


def process_salary_analysis(**context):
    df = pd.read_csv(os.path.join(DATA_DIR, "raw_data.csv"))
    avg_salary = df["salary"].mean()
    median_salary = df["salary"].median()
    pd.DataFrame(
        [{"metric": "average_salary", "value": avg_salary}, {"metric": "median_salary", "value": median_salary}]
    ).to_csv(os.path.join(DATA_DIR, "salary_analysis.csv"), index=False)
    print(f"Salary analysis completed: average salary {avg_salary:.2f}")


def generate_reports(**context):
    demographics = pd.read_csv(os.path.join(DATA_DIR, "demographics.csv"))
    salary = pd.read_csv(os.path.join(DATA_DIR, "salary_analysis.csv"))

    total_employees = demographics.loc[demographics["metric"] == "total_employees", "value"].iloc[0]
    avg_age = demographics.loc[demographics["metric"] == "average_age", "value"].iloc[0]
    avg_salary = salary.loc[salary["metric"] == "average_salary", "value"].iloc[0]
    median_salary = salary.loc[salary["metric"] == "median_salary", "value"].iloc[0]

    report = (
        "DATA PROCESSING PIPELINE REPORT\n"
        "===============================\n"
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        f"Total employees processed: {int(total_employees)}\n"
        f"Average age: {avg_age:.2f} years\n"
        f"Average salary: {avg_salary:.2f}\n"
        f"Median salary: {median_salary:.2f}\n"
        "Pipeline executed successfully with parallel processing.\n"
    )
    with open(os.path.join(DATA_DIR, "final_report.txt"), "w") as f:
        f.write(report)
    print("Final report generated successfully")


start_task = EmptyOperator(task_id="start_pipeline", dag=dag)

generate_data_task = PythonOperator(
    task_id="generate_sample_data", python_callable=generate_sample_data, dag=dag
)

validate_data_task = PythonOperator(
    task_id="validate_data", python_callable=validate_data, dag=dag
)

process_demographics_task = PythonOperator(
    task_id="process_demographics", python_callable=process_demographics, dag=dag
)

process_salary_task = PythonOperator(
    task_id="process_salary_analysis", python_callable=process_salary_analysis, dag=dag
)

system_check_task = BashOperator(
    task_id="system_health_check",
    bash_command=(
        'echo "System Health Check Report" > ~/airflow/data/system_health.txt && '
        'echo "Timestamp: $(date)" >> ~/airflow/data/system_health.txt && '
        'df -h >> ~/airflow/data/system_health.txt && '
        'echo "Health check completed"'
    ),
    dag=dag,
)

generate_reports_task = PythonOperator(
    task_id="generate_final_reports", python_callable=generate_reports, dag=dag
)

end_task = EmptyOperator(task_id="end_pipeline", dag=dag)

start_task >> generate_data_task >> validate_data_task
validate_data_task >> [process_demographics_task, process_salary_task, system_check_task]
[process_demographics_task, process_salary_task, system_check_task] >> generate_reports_task >> end_task
