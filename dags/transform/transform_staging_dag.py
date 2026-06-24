from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

with DAG(...) as dag:

    stg_customers = SQLExecuteQueryOperator(
        task_id="stg_customers",
        conn_id="postgres_default",
        sql="sql/staging/stg_customers.sql"
    )

    stg_orders = SQLExecuteQueryOperator(
        task_id="stg_orders",
        conn_id="postgres_default",
        sql="sql/staging/stg_orders.sql"
    )

    [stg_customers, stg_orders]