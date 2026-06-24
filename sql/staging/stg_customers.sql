TRUNCATE stg_customers;

INSERT INTO stg_customers
SELECT
    customer_id,
    TRIM(name),
    LOWER(email),
    INITCAP(city)
FROM raw_customers;