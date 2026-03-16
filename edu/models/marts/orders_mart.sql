{#
  [Model Information]
  - Name: orders_mart
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 주문 및 주문 항목 데이터를 결합하고 날짜 간격으로 필터링하는 마트 모델.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{% set start, end = get_date_intervals() %}

{% set before_sql %}
delete from {{this}} where order_date >= '{{ start }}'::timestamp and order_date < '{{ end }}'::timestamp
{% endset %}

{% do run_query(before_sql) if execute %}

with orders as (
     select
           order_id
         , customer_id
         , order_date
         , total_amount
     from {{ ref('stg_order') }}
     where 1=1
       and order_date >= '{{ start }}'::timestamp
       and order_date < '{{ end }}'::timestamp
),

order_items as (
     select
           order_item_id
         , order_id
         , product_id
         , quantity
         , price
     from {{ ref('stg_order_items') }}
)

select
       o.order_id
     , o.customer_id
     , o.order_date
     , o.total_amount
     , oi.product_id
     , oi.quantity
     , oi.price
     , (oi.quantity * oi.price) as item_total
from orders o
join order_items oi on o.order_id = oi.order_id