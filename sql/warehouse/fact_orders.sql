INSERT INTO fact_orders
(
    order_id,
    customer_id,
    amount
)
SELECT
    order_id,
    customer_id,
    amount
FROM stg_orders
ON CONFLICT(order_id)
DO UPDATE
SET
    amount = EXCLUDED.amount;