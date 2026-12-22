from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def extract(): print("Extract data")
def transform(): print("Clean and transform data")
def load(): print("Load to warehouse")

with DAG("daily_etl", start_date=datetime(2026, 12, 22), schedule="@daily", catchup=False) as dag:
    t1 = PythonOperator(task_id="extract", python_callable=extract)
    t2 = PythonOperator(task_id="transform", python_callable=transform)
    t3 = PythonOperator(task_id="load", python_callable=load)
    t1 >> t2 >> t3
