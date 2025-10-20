from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime

# Импортируем нашу функцию из скрипта
# Airflow будет видеть папку /opt/airflow/scripts, т.к. мы ее смонтировали
from scripts.extract_and_load import run_el_pipeline

with DAG(
    dag_id='crypto_elt_pipeline',
    start_date=datetime(2025, 1, 1),
    schedule_interval='@hourly', # Запуск каждый час
    catchup=False
) as dag:

    # Задача 1: Запуск Python-скрипта (Extract & Load)
    task_extract_load = PythonOperator(
        task_id='extract_and_load',
        python_callable=run_el_pipeline
    )

    # Задача 2: Запуск dbt (Transform)
    # Мы используем BashOperator, чтобы запустить dbt из командной строки
    # Указываем, что dbt нужно искать в папке /opt/airflow/dbt_project
    task_transform = BashOperator(
        task_id='dbt_transform',
        bash_command='cd /opt/airflow/dbt_project && dbt run --profiles-dir .'
        # profiles-dir . - заставит dbt искать profiles.yml в текущей папке
    )

    # Определяем порядок выполнения
    task_extract_load >> task_transform
    