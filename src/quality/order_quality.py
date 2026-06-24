def check_negative_amount(cursor):

    cursor.execute("""
        SELECT *
        FROM stg_orders
        WHERE amount < 0
    """)

    result = cursor.fetchall()

    if result:
        raise Exception(
            "Negative amount ditemukan"
        )