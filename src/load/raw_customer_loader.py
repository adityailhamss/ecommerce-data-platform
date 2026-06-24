from airflow.providers.postgres.hooks.postgres import PostgresHook

def load_customers(df):

    hook = PostgresHook(postgres_conn_id="postgres_default")

    conn = hook.get_conn()
    cur = conn.cursor()

    for _, row in df.iterrows():

        cur.execute("""
            INSERT INTO raw_customers
            (
                customer_id,
                name,
                email,
                city
            )
            VALUES (%s,%s,%s,%s)
        """, (
            row["customer_id"],
            row["name"],
            row["email"],
            row["city"]
        ))

    conn.commit()

    cur.close()
    conn.close()