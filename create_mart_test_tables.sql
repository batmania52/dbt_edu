
-- Create stg.stg_order table
CREATE TABLE IF NOT EXISTS stg.stg_order (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER,
    order_date TIMESTAMP,
    total_amount NUMERIC(10, 2)
);

-- Insert 1000 sample orders
INSERT INTO stg.stg_order (customer_id, order_date, total_amount)
SELECT
    (random() * 100 + 1)::int, -- customer_id between 1 and 100
    '2023-01-01'::timestamp + (random() * (('2024-03-15'::timestamp - '2023-01-01'::timestamp) + '1 day'::interval)),
    (random() * 1000 + 10)::numeric(10, 2) -- total_amount between 10 and 1010
FROM generate_series(1, 1000);

-- Create stg.stg_order_items table
CREATE TABLE IF NOT EXISTS stg.stg_order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price NUMERIC(10, 2)
);

-- Insert sample order items (1 to 5 items per order)
INSERT INTO stg.stg_order_items (order_id, product_id, quantity, price)
SELECT
    o.order_id,
    (random() * 50 + 1)::int, -- product_id between 1 and 50
    (random() * 5 + 1)::int,  -- quantity between 1 and 5
    (random() * 100 + 5)::numeric(10, 2) -- price between 5 and 105
FROM stg.stg_order o
CROSS JOIN generate_series(1, (random() * 5 + 1)::int) AS item_count;
