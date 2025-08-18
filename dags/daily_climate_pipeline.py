from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from datetime import timedelta

from src.extractors.csv_extractor import extract_csv
from src.extractors.postgres_extractor import extract_from_postgres
from src.utils.data_utils import log_message, handle_failure

def _extract_csv_data():
    # Simular extração de dados CSV (substituir por caminho real do arquivo)
    df = extract_csv("/app/data/climate_data.csv")
    if df is not None:
        log_message("INFO", "Dados CSV extraídos com sucesso.", rows=len(df))
    else:
        handle_failure("extract_csv_data", "Falha na extração de dados CSV.")
        raise ValueError("Falha na extração de dados CSV.")

def _extract_postgres_data():
    # Simular extração de dados do PostgreSQL
    df = extract_from_postgres("postgresql+psycopg2://climate_user:secure_password@postgres/climate_data", "raw_health_data")
    if df is not None:
        log_message("INFO", "Dados do PostgreSQL extraídos com sucesso.", rows=len(df))
    else:
        handle_failure("extract_postgres_data", "Falha na extração de dados do PostgreSQL.")
        raise ValueError("Falha na extração de dados do PostgreSQL.")

with DAG(
    dag_id=\'daily_climate_pipeline\',
    start_date=days_ago(1),
    schedule_interval=timedelta(days=1),
    catchup=False,
    tags=[\'climate\', \'health\', \'daily\'],
) as dag:
    start_task = BashOperator(
        task_id=\'start_pipeline\',
        bash_command=\'echo "Iniciando pipeline diário de clima e saúde"\',
    )

    extract_climate_csv = PythonOperator(
        task_id=\'extract_climate_csv\',
        python_callable=_extract_csv_data,
    )

    extract_health_postgres = PythonOperator(
        task_id=\'extract_health_postgres\',
        python_callable=_extract_postgres_data,
    )

    dbt_run = BashOperator(
        task_id=\'run_dbt_models\',
        bash_command=\'cd /opt/airflow/dbt_project && dbt run --project-dir . --profiles-dir .\',
    )

    dbt_test = BashOperator(
        task_id=\'run_dbt_tests\',
        bash_command=\'cd /opt/airflow/dbt_project && dbt test --project-dir . --profiles-dir .\',
    )

    end_task = BashOperator(
        task_id=\'end_pipeline\',
        bash_command=\'echo "Pipeline diário de clima e saúde concluído"\',
    )

    start_task >> [extract_climate_csv, extract_health_postgres] >> dbt_run >> dbt_test >> end_task


