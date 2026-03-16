CREATE SCHEMA IF NOT EXISTS admin;

CREATE TABLE IF NOT EXISTS admin.dbt_log (
    dbt_invocation_id VARCHAR(255),
    model_name VARCHAR(255),
    status VARCHAR(50),
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    execution_time_seconds INTEGER,
    rows_affected INTEGER,
    variables JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (dbt_invocation_id, model_name)
);