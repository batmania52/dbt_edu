
CREATE TABLE IF NOT EXISTS stg.stg_test002 (
    id INTEGER,
    name VARCHAR(100),
    value INTEGER,
    created_at TIMESTAMP,
    dbt_dttm TIMESTAMP WITHOUT TIME ZONE,
    reg_dttm TIMESTAMP
);

INSERT INTO stg.stg_test002 (id, name, value, created_at, dbt_dttm, reg_dttm)
SELECT
    t1.id,
    t1.name,
    t1.value,
    t1.created_at,
    t1.dbt_dttm,
    '2025-01-01'::timestamp + (random() * (('2026-03-15'::timestamp - '2025-01-01'::timestamp) + '1 day'::interval))
FROM stg.stg_test001 AS t1
LIMIT 2000;
