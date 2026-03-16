{#
  [Model Information]
  - Name: stg_customer
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 고객 데이터를 위한 스테이징 모델, 더미 데이터 생성 및 날짜 간격으로 필터링.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{{ config(materialized='incremental', incremental_strategy='append') }}

{% set start_date, end_date = get_date_intervals() %}

{% if adapter.get_relation(this.database, this.schema, this.table) %}
{% set before_sql %}
delete from {{this}} where registration_date >= '{{ start_date }}'::timestamp and registration_date < '{{ end_date }}'::timestamp
{% endset %}

{% do run_query(before_sql) if execute %}
{% endif %}

select
    id as customer_id
  , 'Customer ' || id as customer_name
  , 'customer' || id || '@example.com' as customer_email
  , (current_date - (id % 365) * interval '1 day')::date as registration_date
from (
  select generate_series(1, 10000) as id
) as customers
where 1=1
  and (current_date - (id % 365) * interval '1 day')::date >= '{{ start_date }}'::date
  and (current_date - (id % 365) * interval '1 day')::date < '{{ end_date }}'::date