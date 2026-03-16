{#
  [Model Information]
  - Name: stg_test002
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: test002 데이터를 날짜 간격으로 필터링하는 스테이징 모델.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{% set start_date, end_date = get_date_intervals() %}

{% set before_sql %}
delete from {{this}} where reg_dttm >= '{{ start_date }}' and reg_dttm < '{{ end_date }}'
{% endset %}

{% do run_query(before_sql) if execute %}

select
     id
   , name
   , reg_dttm
from {{ source('edu', 'test002') }}
where 1=1
  and reg_dttm >= '{{ start_date }}'
  and reg_dttm < '{{ end_date }}'