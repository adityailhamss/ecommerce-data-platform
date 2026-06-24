def check_duplicate_customer(cursor):

    cursor.execute("""
        SELECT customer_id
        FROM stg_customers
        GROUP BY customer_id
        HAVING COUNT(*) > 1
    """)

    result = cursor.fetchall()

    if result:
        raise Exception(
            "Duplicate customer ditemukan"
        )