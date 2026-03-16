# 💡 Project Instructions

# DBT 프로젝트 개발 가이드라인

이 문서는 DBT 프로젝트 개발 시 준수해야 할 규칙과 지침을 설명합니다.

*   [1. 일반 규칙 및 SQL 작성 규칙](refs/docs/dbt_project_rules.md)
*   [2. 표준 프로젝트 디렉토리 구조](#2-표준-프로젝트-디렉토리-구조)
*   [3. 모델 개발 규칙](#3-모델-개발-규칙)
    *   [3.1. 모델 헤더 규칙](refs/docs/model_header_rules.md)
    *   [3.2. SQL 작성 규칙](refs/docs/dbt_project_rules.md)
*   [4. 모델 실행 규칙](refs/docs/model_execution_rules.md)
*   [5. Schema 파일 설정 지침](refs/docs/schema_file_config.md)
*   [6. 🛠️ Data Integrity Auditor 실행 지침](refs/docs/auditor_guidelines.md)
*   [7. 데이터 모델 상세 검증 지침](refs/docs/verification_guidelines.md)

---
model: gemini-2.5-flash
env:
  GOOGLE_WORKSPACE_PROJECT_ID: "mygws"
  MAIL_CHECK: "gws gmail +triage --format json | jq '.messages[0:5]'"
---

# Global Settings
- 이 파일은 특정 프로젝트 외에 공통으로 사용하는 기본 설정입니다.
- gws CLI를 사용하여 메일과 드라이브를 조회할 때 이 설정을 참조합니다.

## 2. 표준 프로젝트 디렉토리 구조

```text
.
├── create_and_insert_test_data.sql
├── create_dbt_log_table.sql
├── create_mart_test_tables.sql
├── create_raw_tables.sql
├── create_stg_table.sql
├── create_stg_test002_table.sql
├── dbconf.json
├── dbt_log_table_content.txt
├── dbt_log_variables_content.txt
├── dbt_run_output_table.txt
├── dbt_run_output.txt
├── drop_dbt_log_table.sql
├── edu                         # DBT 프로젝트 루트
│   ├── analyses                # SQL 분석 스크립트
│   ├── dbt_packages            # dbt 외부 패키지
│   ├── dbt_project.yml
│   ├── logs                    # dbt 실행 로그
│   │   ├── dbt.log
│   │   └── dbt.log.1
│   ├── macros                  # 사용자 정의 dbt 매크로
│   │   ├── generate_schema_name.sql
│   │   ├── get_date_intervals.sql
│   │   ├── log_all_model_results.sql
│   │   └── log_model_start.sql
│   ├── models                  # dbt 모델
│   │   ├── marts               # 최종 분석 및 BI를 위한 마트 모델
│   │   ├── sources.yml
│   │   └── stg                 # 원본 데이터를 스테이징하는 모델
│   ├── README.md
│   ├── seeds                   # 정적 데이터 파일 (CSV 등)
│   ├── snapshots               # 데이터 스냅샷
│   ├── target                  # dbt 컴파일 및 실행 결과
│   │   ├── catalog.json
│   │   ├── compiled
│   │   ├── graph_summary.json
│   │   ├── graph.gpickle
│   │   ├── index.html
│   │   ├── manifest.json
│   │   ├── partial_parse.msgpack
│   │   ├── perf_info.json
│   │   ├── run
│   │   ├── run_results.json
│   │   └── semantic_manifest.json
│   └── tests                   # 데이터 품질 테스트
├── final_output.txt
├── GEMINI.md.bak
├── logs                        # 프로젝트 레벨 로그 (dbt 외)
│   └── dbt.log
├── profiles_content.txt
├── refs                        # 참조 영역 (DDL, 데이터, 문서, Python 스크립트 등)
│   ├── datas                   # 추출된 원본 CSV 데이터 파일
│   │   ├── edu_order_items.csv
│   │   ├── edu_order.csv
│   │   ├── edu_raw_customers.csv
│   │   └── edu_raw_products.csv
│   ├── ddls                    # 테이블 DDL 스크립트
│   │   ├── edu_order.sql
│   │   ├── edu_order_items.sql
│   │   ├── edu_raw_customers.sql
│   │   ├── edu_raw_products.sql
│   │   ├── marts_customer_churn_risk_mart.sql
│   │   ├── marts_orders_customers_mart.sql
│   │   ├── marts_orders_mart.sql
│   │   ├── marts_orders_products_mart.sql
│   │   ├── stg_my_first_dbt_model.sql
│   │   ├── stg_stg_customer.sql
│   │   ├── stg_stg_order.sql
│   │   ├── stg_stg_order_items.sql
│   │   └── stg_stg_product.sql
│   ├── docs                    # 교육 커리큘럼 및 문서
│   │   └── dbt_training_curriculum.md
│   ├── models                  # 외부 또는 참조 모델 SQL 파일
│   │   ├── tb_stk_ft_od2.sql
│   │   └── tb_stk_ft.sql
│   └── python                  # Python 유틸리티 스크립트 (dbt audit 등)
│       ├── check_table_data.py
│       ├── check_table_schema.py
│       ├── compare_schemas.py
│       ├── dbt_audit.py
│       ├── dbt_audit2.py
│       ├── execute_sql_script.py
│       ├── extract_affected_rows.py
│       ├── extract_run_results_summary.py
│       ├── query_dbt_log.py
│       └── test_db_connection.py
└── tools                       # 프로젝트 관리 및 자동화를 위한 Python 스크립트 (데이터 로드/추출/검증 등)
    ├── add_order_data.py
    ├── auditor.py
    ├── check_original_order_dates.py
    ├── create_raw_customers_table.py
    ├── create_raw_products_table.py
    ├── execute_all_ddls.py
    ├── extract_data_to_csv.py
    ├── generate_ddl_from_stg_schema.py
    ├── get_schema_details.py
    ├── get_table_date_range.py
    ├── load_data_from_csv.py
    ├── manage_schemas_for_test.py
    ├── sample_data_verifier.py
    ├── verify_loaded_data.py
    ├── verify_mart_customer_churn_risk_mart.py
    ├── verify_mart_orders_customers_mart.py
    ├── verify_mart_orders_mart.py
    └── verify_mart_orders_products_mart.py