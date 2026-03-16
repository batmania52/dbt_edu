{#
  [Model Information]
  - Name: stg_product
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 제품 데이터를 위한 스테이징 모델, 더미 데이터 생성 및 날짜 간격으로 필터링.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{{ config(materialized='incremental', incremental_strategy='append') }}

{% set start_date, end_date = get_date_intervals() %}

{% if adapter.get_relation(this.database, this.schema, this.table) %}
{% set before_sql %}
delete from {{this}} where created_date >= '{{ start_date }}'::timestamp and created_date < '{{ end_date }}'::timestamp
{% endset %}

{% do run_query(before_sql) if execute %}
{% endif %}

select
    id as product_id
  , 'Product ' || id as product_name
  , case (id % 3)
      when 0 then 'Electronics'
      when 1 then 'Books'
      else 'Home Goods'
    end as product_category
  , (random() * 100 + 1)::numeric(10, 2) as price
  , (current_date - (id % 365) * interval '1 day')::date as created_date
from (
  select generate_series(1, 10000) as id
) as products
where 1=1
  and (current_date - (id % 365) * interval '1 day')::date >= '{{ start_date }}'::date
  and (current_date - (id % 365) * interval '1 day')::date < '{{ end_date }}'::date