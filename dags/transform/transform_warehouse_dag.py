from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

with DAG(...) as dag:

    dim_customer = SQLExecuteQueryOperator(
        task_id="dim_customer",
        conn_id="postgres_default",
        sql="sql/warehouse/dim_customer.sql"
    )

    fact_orders = SQLExecuteQueryOperator(
        task_id="fact_orders",
        conn_id="postgres_default",
        sql="sql/warehouse/fact_orders.sql"
    )

    [dim_customer, fact_orders]