
CREATE SCHEMA IF NOT EXISTS edu;

CREATE TABLE IF NOT EXISTS edu.test001 (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    value INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO edu.test001 (name, value)
SELECT
    'name_' || generate_series,
    (random() * 1000)::int
FROM generate_series(1, 1000);
