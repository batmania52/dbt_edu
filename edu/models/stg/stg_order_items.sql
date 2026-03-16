{#
  [Model Information]
  - Name: stg_order_items
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 주문 항목 데이터를 위한 스테이징 모델, 매 실행 시 테이블을 잘라냄.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{% set start_date, end_date = get_date_intervals() %}

{% set before_sql %}
truncate table {{this}}
{% endset %}

{% do run_query(before_sql) if execute %}

select
     id as order_item_id
   , order_id
   , product_id
   , quantity
   , price::numeric(10, 2) as price
from {{ source('edu', 'order_items') }}