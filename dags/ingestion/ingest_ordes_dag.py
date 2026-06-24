from airflow import DAG
from airflow.operators.python import PythonOperator

from src.extract.order_csv import read_orders
from src.load.raw_order_loader import load_orders

from datetime import datetime

def process_order():

    df = read_orders(
        "/data/orders.csv"
    )

    load_orders(df)

with DAG(
    dag_id="ingest_orders",
    start_date=datetime(2026,1,1),
    catchup=False
) as dag:

    ingest = PythonOperator(
        task_id="load_order_raw",
        python_callable=process_order
    )