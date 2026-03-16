{#
  [Model Information]
  - Name: customer_churn_risk_mart
  - Developer: hjpark
  - Created At: 2026-03-16
  - Description: 고객 및 주문 데이터를 결합하여 고객 이탈 위험을 분석하는 마트 모델.
  
  [Update History]
  - 2026-03-16: 최초 생성 (hjpark)
#}

{{ config(materialized='incremental', incremental_strategy='append') }}

{% set analysis_date = run_started_at.strftime('%Y-%m-%d') %}

{% if adapter.get_relation(this.database, this.schema, this.table) %}
{% set before_sql %}
delete from {{this}} where analysis_date = '{{ analysis_date }}'::date
{% endset %}

{% do run_query(before_sql) if execute %}
{% endif %}

with customer_orders as (
    select
          customer_id
        , max(order_date) as last_order_date
        , count(order_id) as total_orders
        , avg(total_amount) as avg_order_value
    from {{ ref('stg_order') }}
    group by 1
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
      c.customer_id
    , c.customer_name
    , c.customer_email
    , c.registration_date
    , co.last_order_date
    , (current_date - co.last_order_date::date) as days_since_last_order
    , co.total_orders
    , co.avg_order_value
    , ( (current_date - co.last_order_date::date) * 0.5 - co.total_orders * 0.1 )::numeric(10, 2) as churn_risk_score
    , case
        when ( (current_date - co.last_order_date::date) * 0.5 - co.total_orders * 0.1 ) > 50 then 'High'
        when ( (current_date - co.last_order_date::date) * 0.5 - co.total_orders * 0.1 ) > 20 then 'Medium'
        else 'Low'
      end as churn_risk_segment
    , '{{ analysis_date }}'::date as analysis_date
from customers c
left join customer_orders co
  on c.customer_id = co.customer_id
where co.customer_id is not null -- Only include customers who have placed at least one order