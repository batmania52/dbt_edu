{#
  [Model Information]
  - Name: stg_order
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 주문 데이터를 날짜 간격으로 필터링하는 스테이징 모델.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{% set start_date, end_date = get_date_intervals() %}

{% set before_sql %}
delete from {{this}} where order_date >= '{{ start_date }}' and order_date < '{{ end_date }}'
{% endset %}

{% do run_query(before_sql) if execute %}

select
     id as order_id
   , customer_id
   , order_date
   , total_amount
from {{ source('edu', 'order') }}
where 1=1
  and order_date >= '{{ start_date }}'
  and order_date < '{{ end_date }}'