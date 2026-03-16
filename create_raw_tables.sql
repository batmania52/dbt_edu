CREATE SCHEMA IF NOT EXISTS edu;

-- Create edu.order table
CREATE TABLE IF NOT EXISTS edu.order (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER,
    order_date TIMESTAMP,
    total_amount DECIMAL(10, 2)
);

-- Insert dummy data into edu.order
INSERT INTO edu.order (customer_id, order_date, total_amount)
SELECT
    (random() * 100)::int + 1 AS customer_id,
    NOW() - (random() * 365 || ' days')::interval AS order_date,
    (random() * 1000)::decimal(10, 2) AS total_amount
FROM generate_series(1, 50);

-- Create edu.order_items table
CREATE TABLE IF NOT EXISTS edu.order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price DECIMAL(10, 2)
);

-- Insert dummy data into edu.order_items
INSERT INTO edu.order_items (order_id, product_id, quantity, price)
SELECT
    o.id AS order_id,
    (random() * 50)::int + 1 AS product_id,
    (random() * 10)::int + 1 AS quantity,
    (random() * 100)::decimal(10, 2) AS price
FROM edu.order o
CROSS JOIN generate_series(1, 3) AS gs
ORDER BY o.id, gs;

-- Create edu.test002 table
CREATE TABLE IF NOT EXISTS edu.test002 (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    value INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    reg_dttm TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert dummy data into edu.test002
INSERT INTO edu.test002 (name, value)
SELECT
    'test002_name_' || generate_series,
    (random() * 500)::int
FROM generate_series(1, 20);
