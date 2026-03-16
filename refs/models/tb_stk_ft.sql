/********************************************************************
* 작 업 명 : tb_stk_ft
* 파 일 명 : tb_stk_ft.sql
* 작 성 일 : 2026-02-13
* 작 성 자 : 박효진
* 설    명 : 
********************************************************************
* 버전&변경내역
*      1.0    2026-02-13  :   박효진 최초작성
********************************************************************/

/********************************************************************
*                                                 ASIS JOB COMMENT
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
{% set before_sql%}
begin;
delete from {{this}} where  datecd between {{start}} and {{end}};
{% endset %}
{# 사전 작업 쿼리 실행 #}
{{ update_logging(start, end) }}
{% do run_query(before_sql) %}
{# Config 설정 #}

{{
    config(
        materialized=materialized,
        incremental_strategy=incremental_strategy, 
        tags=tag,
    )
}}

{# SQL 본문 실행 시작 #}
select datecd::date                               AS datecd
     , storecd::varchar(15)                       AS storecd
     , goodcd::varchar(39)                        AS goodcd
     , purchasecd::varchar(27)                    AS purchasecd
     , distcd::varchar(18)                        AS distcd
     , rgncd::varchar(6)                          AS rgncd
     , ngood_yn::varchar(3)                       AS ngood_yn
     , round(odr_qty, 2)::numeric(11, 2)          AS odr_qty            
     , odr_amt::numeric(13)                       AS odr_amt
     , round(in_qty, 2)::numeric(11, 2)           AS in_qty      
     , in_amt::numeric(13)                        AS in_amt
     , round(rtn_qty, 2)::numeric(11, 2)          AS rtn_qty            
     , rtn_amt::numeric(13)                       AS rtn_amt
     , round(buy_qty, 2)::numeric(11, 2)          AS buy_qty            
     , buy_amt::numeric(13)                       AS buy_amt
     , round(bodr_qty, 2)::numeric(11, 2)         AS bodr_qty            
     , bodr_amt::numeric(13)                      AS bodr_amt
     , round(noin_qty, 2)::numeric(11, 2)         AS noin_qty            
     , noin_amt::numeric(13)                      AS noin_amt
     , plnsal_amt::numeric(13)                    AS plnsal_amt
     , plnsalprf_amt::numeric(13)                 AS plnsalprf_amt      
     , round(sal_qty, 2)::numeric(11, 2)          AS sal_qty            
     , ntsal_camt::numeric(13)                    AS ntsal_camt
     , tsal_amt::numeric(13)                      AS tsal_amt
     , ntsal_amt::numeric(13)                     AS ntsal_amt
     , bnty_amt::numeric(13)                      AS bnty_amt
     , salprf_amt::numeric(13)                    AS salprf_amt
     , cust_cnt::numeric(9)                       AS cust_cnt
     , round(prev_qty, 2)::numeric(11, 2)         AS prev_qty            
     , prev_amt::numeric(13)                      AS prev_amt
     , round(stk_qty, 2)::numeric(11, 2)          AS stk_qty            
     , stk_amt::numeric(13)                       AS stk_amt
     , round(stkdiff_qty, 2)::numeric(11, 2)      AS stkdiff_qty            
     , stkdiff_amt::numeric(13)                   AS stkdiff_amt      
     , round(sc_salchg_qty, 2)::numeric(11, 2)    AS sc_salchg_qty                  
     , sc_salchg_amt::numeric(13)                 AS sc_salchg_amt      
     , round(pos_salchg_qty, 2)::numeric(11, 2)   AS pos_salchg_qty                  
     , pos_salchg_amt::numeric(13)                AS pos_salchg_amt      
     , round(khai_salchg_qty, 2)::numeric(11, 2)  AS khai_salchg_qty                  
     , khai_salchg_amt::numeric(13)               AS khai_salchg_amt      
     , round(kb_salchg_qty, 2)::numeric(11, 2)    AS kb_salchg_qty                  
     , kb_salchg_amt::numeric(13)                 AS kb_salchg_amt      
     , store_cnt::numeric(6)                      AS store_cnt
     , getdate()::timestamp                       AS etl_regi_dttm 
     , getdate()::timestamp                       AS dbt_dtm 
  from {{ref('tb_stk_ft_od2')}}
 where   datecd between {{start}} and {{end}}
   and   abs(coalesce(odr_qty, 0)) 
       + abs(coalesce(odr_amt, 0)) 
       + abs(coalesce(in_qty, 0)) 
       + abs(coalesce(in_amt, 0)) 
       + abs(coalesce(rtn_qty, 0)) 
       + abs(coalesce(rtn_amt, 0)) 
       + abs(coalesce(buy_qty, 0)) 
       + abs(coalesce(buy_amt, 0)) 
       + abs(coalesce(bodr_qty, 0)) 
       + abs(coalesce(bodr_amt, 0)) 
       + abs(coalesce(noin_qty, 0)) 
       + abs(coalesce(noin_amt, 0)) 
       + abs(coalesce(plnsal_amt, 0)) 
       + abs(coalesce(plnsalprf_amt, 0)) 
       + abs(coalesce(sal_qty, 0)) 
       + abs(coalesce(ntsal_camt, 0)) 
       + abs(coalesce(tsal_amt, 0)) 
       + abs(coalesce(ntsal_amt, 0)) 
       + abs(coalesce(bnty_amt, 0)) 
       + abs(coalesce(salprf_amt, 0)) 
       + abs(coalesce(cust_cnt, 0)) 
       + abs(coalesce(prev_qty, 0)) 
       + abs(coalesce(prev_amt, 0)) 
       + abs(coalesce(stk_qty, 0)) 
       + abs(coalesce(stk_amt, 0)) 
       + abs(coalesce(stkdiff_qty, 0)) 
       + abs(coalesce(stkdiff_amt, 0)) <> 0
{# SQL 본문 실행 종료 #}