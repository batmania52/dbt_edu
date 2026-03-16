import subprocess
import os
import json
import pandas as pd
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta

# 1. 경로 설정
CONF_PATH = "/Users/macbook/projects/edu/dbconf.json"
DBT_PROJECT_DIR = "/Users/macbook/projects/edu/edu"

# 2. 설정 파일에서 DB 정보 로드
def get_engine_from_conf(conf_path):
    if not os.path.exists(conf_path):
        raise FileNotFoundError(f"Config file not found: {conf_path}")
    
    with open(conf_path, 'r') as f:
        config = json.load(f)
    
    db_info = config.get("postgres_remote")
    if not db_info:
        raise KeyError("Section 'postgres_remote' not found in config file.")
    
    url = f"postgresql://{db_info['user']}:{db_info['password']}@{db_info['host']}:{db_info['port']}/{db_info['database']}"
    return create_engine(url)

engine = get_engine_from_conf(CONF_PATH)

def run_dbt_compile(model_name):
    """지정된 dbt 프로젝트 경로에서 컴파일 실행"""
    result = subprocess.run(
        f"dbt compile --select {model_name}",
        shell=True,
        cwd=DBT_PROJECT_DIR, # dbt 프로젝트 루트에서 실행
        capture_output=True,
        text=True
    )
    return result.stdout

def get_meta_info(table_name, col_name):
    """컬럼 타입 및 날짜 포맷 확인 (5~6번)"""
    with engine.connect() as conn:
        query = text(f"""
            SELECT data_type FROM information_schema.columns 
            WHERE table_name = '{table_name.lower()}' AND column_name = '{col_name.lower()}'
        """)
        res = conn.execute(query).fetchone()
        if not res: return 'varchar', '%Y-%m-%d'
        
        col_type = res[0].lower()
        if 'timestamp' in col_type or 'date' in col_type:
            return 'date', '%Y-%m-%d'
        
        # VARCHAR 샘플링을 통한 포맷 추론
        sample = conn.execute(text(f"SELECT {col_name} FROM {table_name} WHERE {col_name} IS NOT NULL LIMIT 1")).fetchone()
        if sample:
            val = str(sample[0])
            fmt = '%Y%m%d' if len(val) == 8 and val.isdigit() else '%Y-%m-%d'
            return 'varchar', fmt
        return 'varchar', '%Y-%m-%d'

def audit_runner(model_name, date_col, start_date, end_date):
    print(f"\n{'='*65}")
    print(f" Integrity Check: [{model_name}] | Mode: {'Full' if date_col=='all' else 'Daily'}")
    print(f"{'='*65}")

    # 3번: dbt compile 실행
    model_schema = model_name.split('.')[0]
    model_name = model_name.split('.')[1]
    run_dbt_compile(model_name)
    
    # 수정된 컴파일 경로 (dbt 프로젝트 하위 target 폴더)
    compiled_path = os.path.join(DBT_PROJECT_DIR, f"target/compiled/edu/models/{model_schema}/{model_name}.sql")
    
    if not os.path.exists(compiled_path):
        # 만약 models 폴더 하위에 서브디렉토리가 있다면 탐색이 필요할 수 있습니다.
        print(f"Error: Compiled SQL not found at {compiled_path}")
        return
    
    with open(compiled_path, 'r') as f:
        compiled_sql = f.read()

    with engine.connect() as conn:
        # 4번: 'all' 조건 처리
        if date_col.lower() == 'all':
            query = f"""
                SELECT 
                    (SELECT COUNT(*) FROM ({compiled_sql}) as src) as s_cnt,
                    (SELECT COUNT(*) FROM {model_schema}.{model_name}) as t_cnt
            """
            res = conn.execute(text(query)).fetchone()
            diff = res[0] - res[1]
            status = "✅ OK" if diff == 0 else "❌ DIFF"
            print(f"| TOTAL | Source: {res[0]:>12,} | Target: {res[1]:>12,} | Diff: {diff:>8,} | {status}")
            return

        else:
            # 일단위 루프 처리
            _, date_fmt = get_meta_info(model_name, date_col)
            curr = datetime.strptime(start_date, '%Y-%m-%d')
            end = datetime.strptime(end_date, '%Y-%m-%d')

            print(f"| {'Date':<10} | {'Source':>14} | {'Target':>14} | {'Diff':>8} | Status")
            print(f"|{'-'*12}|{'-'*16}|{'-'*16}|{'-'*10}|{'-'*8}")

            while curr <= end:
                formatted_date = curr.strftime(date_fmt)
                print(compiled_sql)
                # 7번: CTE 조합 쿼리
                query = f"""
                    WITH s AS (SELECT COUNT(*) as cnt FROM ({compiled_sql}) as src WHERE {date_col} = '{formatted_date}'),
                        t AS (SELECT COUNT(*) as cnt FROM {model_schema}.{model_name} WHERE {date_col} = '{formatted_date}')
                    SELECT s.cnt, t.cnt FROM s, t
                """
                print(query)
                res = conn.execute(text(query)).fetchone()
                s_cnt, t_cnt = res[0], res[1]
                diff = s_cnt - t_cnt
                status = " " if diff == 0 else "🚨 DIFF"
                
                print(f"| {curr.strftime('%Y-%m-%d')} | {s_cnt:>14,} | {t_cnt:>14,} | {diff:>8,} | {status}")
                curr += timedelta(days=1)

if __name__ == "__main__":
    # 실행 테스트
    # audit_runner('모델명', '날짜컬럼_혹은_all', '시작일', '종료일')
    audit_runner('marts.orders_mart', 'all', '2026-03-01', '2026-03-05')