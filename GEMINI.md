# 💡 Project Instructions

# DBT 프로젝트 개발 가이드라인

이 문서는 DBT 프로젝트 개발 시 준수해야 할 규칙과 지침을 설명합니다.

## 1. 일반 규칙

*   **dbt docs 사용 금지**: 테스트 시 `dbt docs`는 절대 사용하지 마십시오.
*   **반복 오류 처리**: 테스트 시 같은 에러가 5번 이상 반복되면 시도를 중단하고 에러 내용을 보고하십시오.
*   **dbt_project.yml 수정**: 별도의 요청이 없으면 `dbt_project.yml` 파일 수정을 금지합니다. 필요하다고 판단되면 사용자에게 확인을 받으십시오.
*   **md 파일 재확인**: `md` 파일을 다시 읽으라는 명령이 있으면 명령 직후 해당 파일을 다시 읽으십시오.
*   **DB 접속 정보**: DB 접속이 필요할 경우 `dbconf.json` 파일의 정보를 통해 접근하십시오.

## 2. 표준 프로젝트 디렉토리 구조

```text
.
├── edu                         # DBT 프로젝트 루트
│   ├── analyses                
│   ├── dbt_packages
│   ├── logs
│   ├── macros                  # DBT 매크로
│   ├── models                  # DBT Models
│   │   ├── marts
│   │   └── stg
│   ├── seeds
│   ├── snapshots
│   ├── target
│   │   ├── compiled
│   │   │   └── edu
│   │   └── run
│   │       └── edu
│   └── tests
├── logs
└── refs                        # 참조 영역, 어떤파일을 참조하라고 할때 우선적으로 여기 확인
```

## 3. 모델 개발 규칙

### 3.1. 모델 헤더 규칙

모든 SQL 모델 파일의 최상단에는 모델의 메타데이터와 변경 이력을 관리하기 위한 헤더를 작성합니다.

*   **주석 형식 및 공백**:
    *   컴파일된 SQL 파일 상단에 불필요한 빈 줄(Newlines)이 생성되는 것을 방지하기 위해 반드시 표준 SQL 주석(`/* */`)이 아닌 **Jinja 주석(`{# ... #}`)** 형식을 사용합니다.
    *   파일의 가장 첫 번째 줄부터 시작하며, 주석 블록 종료 후 `config` 또는 `SELECT` 문 사이에는 **한 줄의 공백**만 허용합니다.

*   **표준 헤더 양식**:
    아래 코드 블록을 복사하여 모델 생성 시 최상단에 부착하고 내용을 기입합니다. (Jinja 주석 내부에서는 변수가 실행되지 않으므로 수동 작성을 원칙으로 합니다.)
    작성자명은 별도의 요청이 없으면 `hjpark`로 합니다.
    **변경 사항 요청이 있어 모델에 반영할 경우 Update History에 반영할것.**

    ```sql
    {#
      [Model Information]
      - Name: [파일명 작성]
      - Developer: [작성자명]
      - Created At: YYYY-MM-DD
      - Description: [모델의 목적 및 핵심 비즈니스 로직 요약]
      
      [Update History]
      - YYYY-MM-DD: 최초 생성 ([작성자명])
      - YYYY-MM-DD: [변경 사항 요약] ([작성자명])
    #}
    ```

### 3.2. SQL 작성 규칙

*   **Config Block**: 모델 생성 시 `config` block을 모델에 넣지 않습니다. (있으면 삭제)
*   **Source/Ref 사용**: `stg` 모델의 source는 `source()`를 사용하고, 그 외의 모델에서는 `ref()`를 사용하십시오.
*   **콤마 위치**: SQL 작성 시 콤마(`,`)는 반드시 맨 앞으로.
*   **콤마 뒤 공백**: 콤마(`,`) 뒤는 반드시 한 칸을 띄웁니다.
*   **들여쓰기**: `indent=5`를 준수합니다.
*   **키워드 정렬**: `from`, `where`, `and` 등은 `select` 절과 뒷 라인을 맞춥니다.
*   **개행 금지**: `case` 등의 구문이나 함수는 되도록이면 개행하지 않습니다.
*   **소문자 변환**: SQL은 따옴표 안의 값과, 주석을 비롯한 데이터에 영향을 끼치는 모든 것을 제외한 나머지는 소문자로 변환합니다.

## 4. 모델 실행 규칙

*   **날짜 변수 형식**: `data_interval_start`, `data_interval_end` 변수의 값은 `Timestamp` 형태로 합니다.
*   **개별 모델 실행**: 개별 모델 실행 시(`dbt run`) 옵션에 `-s` 또는 `--select [모델명]`을 사용합니다.

## 5. Schema 파일 설정 지침

*   **파일 위치**: 각 `schema.yml` 파일은 `models/스키마명` 디렉토리에 둡니다.
*   **테스트 생략**: `yml` 파일 내의 모델 정보에 `tests` 부분은 생략합니다.
*   **Config Block 관리**: `config` 블록은 `schema` 파일에서 관리합니다. 각 모델에 존재 시 `schema`로 옮긴 후 모델에서는 삭제합니다.
*   **Materialization 설정**: 모델 생성 시 `materialized='incremental'`, `incremental_strategy='append'`로만 설정합니다. (`view`는 사용 예정 없음)
*   **컬럼 정보 포함**: 컬럼명, `comment`, 타입, 데이터 길이를 테이블 기준으로 포함합니다. 정보를 모를 경우 DB에 접근해서 직접 정보를 가져와 넣습니다.
    ```컬럼부분 예시
    - name: suplcd
        description: suplcd
        data_type: varchar(18)
    ```
*   **Contract 설정 금지**: `contract` 관련 설정은 `schema.yml` 파일에 직접 넣지 않습니다.

## 6. 🛠️ Data Integrity Auditor 실행 지침

이 프로젝트의 데이터 정합성 검증 도구인 `auditor.py` 실행을 위한 가이드라인입니다.

*   **수정 금지**: 이 프로그램은 별도의 수정 요청이 없으면 수정을 금합니다.

### 6.1. 실행 환경 및 경로

*   **Script**: `/Users/macbook/projects/edu/auditor.py`
*   **Interpreter**: `python3`
*   **Working Directory**: `/Users/macbook/projects/edu/edu` (dbt 프로젝트 루트)

### 6.2. 실행 파라미터 규칙

*   **모델명 자동 완성**: 사용자가 모델명만 언급하면 모델들에서 언급한 모델의 스키마를 찾은 후 `[스키마].[모델명]`으로 적용합니다.
*   **날짜 컬럼 추론1**: `before_sql`에 `truncate`가 있을 경우 `all`을 할당합니다.
*   **날짜 컬럼 추론2**: 컬럼명을 명시하지 않을 경우 모델 내 `before_sql`에서 사용하는 `where` 조건절의 `column`을 우선 사용합니다.
*   **날짜 컬럼 추론3**: 날짜 컬럼 추론2에 부합하지 않을 경우 모델 내 주요 일자 컬럼(예: `order_date`)을 우선 사용합니다.
*   **날짜 형식 변환**: 기간 요청 시 `YYYY-MM-DD` 형식으로 자동 변환하여 인자로 전달합니다.
*   **전수 검사1**: "전체" 혹은 "전수" 검사 요청 시 날짜 컬럼 인자에 `all`을 할당합니다.
*   **전수 검사2**: 모델 `sql` 파일에 `{{start}}`, `{{end}}`가 `sql`에서 사용되지 않을 경우 전수 검사로 간주하고 `all`을 할당합니다.

### 6.3. 결과 보고 및 대응

*   **요약 보고**: 실행 결과 중 `FINAL INTEGRITY SUMMARY` 섹션을 Markdown 표(Table)로 요약하여 출력합니다.
*   **오차 발생 시**: `🚨 DIFF` 발생 구간에 대해 하단의 `DEBUGGING QUERIES`를 함께 제시하며 원인 분석을 제안합니다.
*   **이상 징후 알림**: `⚠️ WARNING` (소스/타겟 모두 0건) 발생 시 데이터 유실 가능성을 사용자에게 즉시 알립니다.