{#
  [Model Information]
  - Name: orders_customers_mart
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 주문 및 고객 데이터를 결합하고 날짜 간격으로 필터링하는 마트 모델.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{{ config(materialized='incremental', incremental_strategy='append') }}

{% set start_date, end_date = get_date_intervals() %}

{% if adapter.get_relation(this.database, this.schema, this.table) %}
{% set before_sql %}
delete from {{this}} where order_date >= '{{ start_date }}'::timestamp and order_date < '{{ end_date }}'::timestamp
{% endset %}

{% do run_query(before_sql) if execute %}
{% endif %}

with orders as (
    select
          order_id
        , customer_id
        , order_date
        , total_amount
    from {{ ref('stg_order') }}
    where 1=1
      and order_date >= '{{ start_date }}'::timestamp
      and order_date < '{{ end_date }}'::timestamp
),

customers as (
    select
          customer_id
        , customer_name
        , customer_email
        , registration_date
    from {{ ref('stg_customer') }}
)

select
      o.order_id
    , o.customer_id
    , c.customer_name
    , c.customer_email
    , o.order_date
    , o.total_amount
    , c.registration_date
from orders o
join customers c
  on o.customer_id = c.customer_id