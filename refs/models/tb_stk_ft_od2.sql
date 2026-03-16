/********************************************************************
* 작 업 명 : tb_stk_ft_od2
* 파 일 명 : tb_stk_ft_od1.sql
* 작 성 일 : 2026-02-12
* 작 성 자 : 박효진
* 설    명 : 
********************************************************************
* 버전&변경내역
*      1.0    2026-02-12  :   박효진 최초작성
********************************************************************/

/********************************************************************
*                        ASIS JOB COMMENT
* 설    명 : ETL TEMP Table load for CVS_TEMP_STK01
********************************************************************/

/********************************************************************

********************************************************************/

{# 로깅 시작 #}
{{ pre_logging() }}

{% set start = to_kst_timestamp('start') %}
{% set end = to_kst_timestamp('end') %}
{% set materialized = 'incremental' %}
{% set incremental_strategy = 'append' %}
{% set tag = ['daily', 'monthly','marts'] %}

{# 변수 초기화 #}

{# 선행에 필요한 SQL문 작성 #}

{# 후행에 필요한 SQL문 작성 #}

{# 사전 작업 쿼리 실행 #}
{{ update_logging(start, end) }}
{{ truncate_all() }}
{# Config 설정 #}

{{
    config(
        materialized=materialized,
        incremental_strategy=incremental_strategy, 
        tags=tag,
    )
}}

{# SQL 본문 실행 시작 #}
select datecd::date                                                                           as datecd
     , storecd_op::varchar(15)                                                                as storecd
     , goodcd::varchar(39)                                                                    as goodcd
     , max(case when trim(purchasecd) = '00' then null else purchasecd end)::varchar(27)      as purchasecd
     , max(distcd)::varchar(18)                                                               as distcd
     , max(rgncd)::varchar(6)                                                                 as rgncd
     , max(ngood_yn)::varchar(3)                                                              as ngood_yn
     , round(sum(odr_qty), 2)::numeric(11, 2)                                                 as odr_qty
     , sum(odr_amt)::numeric(13)                                                              as odr_amt
     , round(sum(in_qty), 2)::numeric(11, 2)                                                  as in_qty
     , sum(in_amt)::numeric(13)                                                               as in_amt
     , round(sum(rtn_qty), 2)::numeric(11, 2)                                                 as rtn_qty
     , sum(rtn_amt)::numeric(13)                                                              as rtn_amt
     , round(sum(buy_qty), 2)::numeric(11, 2)                                                 as buy_qty
     , sum(buy_amt)::numeric(13)                                                              as buy_amt
     , round(sum(bodr_qty), 2)::numeric(11, 2)                                                as bodr_qty
     , sum(bodr_amt)::numeric(13)                                                             as bodr_amt
     , round(sum(noin_qty), 2)::numeric(11, 2)                                                as noin_qty
     , sum(noin_amt)::numeric(13)                                                             as noin_amt
     , sum(plnsal_amt)::numeric(13)                                                           as plnsal_amt
     , sum(plnsalprf_amt)::numeric(13)                                                        as plnsalprf_amt
     , round(sum(sal_qty), 2)::numeric(11, 2)                                                 as sal_qty
     , sum(ntsal_camt)::numeric(13)                                                           as ntsal_camt
     , sum(tsal_amt)::numeric(13)                                                             as tsal_amt
     , sum(ntsal_amt)::numeric(13)                                                            as ntsal_amt
     , sum(bnty_amt)::numeric(13)                                                             as bnty_amt
     , sum(salprf_amt)::numeric(13)                                                           as salprf_amt
     , sum(cust_cnt)::numeric(9)                                                              as cust_cnt
     , round(sum(prev_qty), 2)::numeric(11, 2)                                                as prev_qty
     , sum(prev_amt)::numeric(13)                                                             as prev_amt
     , round(sum(stk_qty), 2)::numeric(11, 2)                                                 as stk_qty
     , sum(stk_amt)::numeric(13)                                                              as stk_amt
     , round(sum(stkdiff_qty), 2)::numeric(11, 2)                                             as stkdiff_qty
     , sum(stkdiff_amt)::numeric(13)                                                          as stkdiff_amt
     , round(sum(sc_salchg_qty), 2)::numeric(11, 2)                                           as sc_salchg_qty
     , sum(sc_salchg_amt)::numeric(13)                                                        as sc_salchg_amt
     , round(sum(pos_salchg_qty), 2)::numeric(11, 2)                                          as pos_salchg_qty
     , sum(pos_salchg_amt)::numeric(13)                                                       as pos_salchg_amt
     , round(sum(khai_salchg_qty), 2)::numeric(11, 2)                                         as khai_salchg_qty
     , sum(khai_salchg_amt)::numeric(13)                                                      as khai_salchg_amt
     , round(sum(kb_salchg_qty), 2)::numeric(11, 2)                                           as kb_salchg_qty
     , sum(kb_salchg_amt)::numeric(13)                                                        as kb_salchg_amt
     , max(store_cnt)::numeric(6)                                                             as store_cnt
     , getdate()::timestamp                                                                   as dbt_dtm
  from {{ref('tb_stk_ft_od1_ext')}}
 group by datecd
     , storecd_op
     , goodcd
{# SQL 본문 실행 종료 #}