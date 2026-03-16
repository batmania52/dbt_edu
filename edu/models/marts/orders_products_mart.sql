{#
  [Model Information]
  - Name: orders_products_mart
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 주문, 주문 항목 및 제품 데이터를 결합하고 날짜 간격으로 필터링하는 마트 모델.
  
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

order_items as (
    select
          order_id
        , product_id
        , quantity
        , price
    from {{ ref('stg_order_items') }}
),

products as (
    select
          product_id
        , product_name
        , product_category
        , price as product_price
        , created_date
    from {{ ref('stg_product') }}
)

select
      o.order_id
    , o.customer_id
    , o.order_date
    , o.total_amount
    , oi.product_id
    , p.product_name
    , p.product_category
    , oi.quantity
    , oi.price::numeric(10, 2) as item_price
    , p.product_price
    , p.created_date as product_created_date
from orders o
join order_items oi
  on o.order_id = oi.order_id
join products p
  on oi.product_id = p.product_id