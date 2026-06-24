from airflow.providers.postgres.hooks.postgres import PostgresHook

def load_orders(df):

    hook = PostgresHook(postgres_conn_id="postgres_default")

    conn = hook.get_conn()
    cur = conn.cursor()

    for _, row in df.iterrows():

        cur.execute("""
            INSERT INTO raw_orders
            (
                order_id,
                customer_id,
                amount
            )
            VALUES (%s,%s,%s)
        """, (
            row["order_id"],
            row["customer_id"],
            row["amount"]
        ))

    conn.commit()

    cur.close()
    conn.close()