from airflow import DAG
from airflow.operators.python import PythonOperator

from src.extract.customer_csv import read_customers
from src.load.raw_customer_loader import load_customers

from datetime import datetime

def process_customer():

    df = read_customers(
        "/data/customers.csv"
    )

    load_customers(df)

with DAG(
    dag_id="ingest_customers",
    start_date=datetime(2026,1,1),
    catchup=False
) as dag:

    ingest = PythonOperator(
        task_id="load_customer_raw",
        python_callable=process_customer
    )