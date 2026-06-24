INSERT INTO dim_customer
(
    customer_id,
    name,
    email,
    city
)
SELECT
    customer_id,
    name,
    email,
    city
FROM stg_customers
ON CONFLICT(customer_id)
DO UPDATE
SET
    name = EXCLUDED.name,
    email = EXCLUDED.email,
    city = EXCLUDED.city;