{#
  [Model Information]
  - Name: stg_test001
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: test001 데이터를 위한 스테이징 모델, 매 실행 시 테이블을 잘라냄.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{% set start_date, end_date = get_date_intervals() %}

{% set before_sql %}
truncate table {{this}}
{% endset %}

{% do run_query(before_sql) if execute %}

select
     id
   , name
   , created_at
from {{ source('edu', 'test001') }}