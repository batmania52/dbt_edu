{#
  [Model Information]
  - Name: stg_customer
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 고객 데이터를 위한 스테이징 모델, 더미 데이터 생성 및 날짜 간격으로 필터링.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}



{% set start_date, end_date = get_date_intervals() %}

{% if adapter.get_relation(this.database, this.schema, this.table) %}
{% set before_sql %}
delete from {{this}} where registration_date >= '{{ start_date }}'::timestamp and registration_date < '{{ end_date }}'::timestamp
{% endset %}

{% do run_query(before_sql) if execute %}
{% endif %}

select
    customer_id
  , customer_name
  , customer_email
  , registration_date
from {{ source('edu', 'raw_customers') }}
where registration_date >= '{{ start_date }}'::date
  and registration_date < '{{ end_date }}'::date