from airflow import DAG
from airflow.providers.cncf.kubernetes.operators.kubernetes_pod import KubernetesPodOperator
from datetime import datetime

with DAG(
    dag_id="example_eks_python_dag",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    run_etl = KubernetesPodOperator(
        task_id="run_etl_job",
        name="etl-job",
        namespace="airflow",
        image="874777258575.dkr.ecr.ap-southeast-1.amazonaws.com/airflow-etl:v1",
        cmds=["python", "main.py"],
        get_logs=True,
        is_delete_operator_pod=True,
        resources={
            "request_cpu": "500m",
            "request_memory": "512Mi",
            "limit_cpu": "1",
            "limit_memory": "1Gi",
        },
    )
