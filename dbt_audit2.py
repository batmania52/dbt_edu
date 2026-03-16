import subprocess
import os
import json
import sys
import argparse
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta

# ==========================================
# 1. 환경 설정 및 경로 (절대 경로 유지)
# ==========================================
CONF_PATH = "/Users/macbook/projects/edu/dbconf.json"
DBT_PROJECT_DIR = "/Users/macbook/projects/edu/edu"

def get_engine():
    with open(CONF_PATH, 'r') as f:
        config = json.load(f)
    db = config["postgres_remote"]
    url = f"postgresql://{db['user']}:{db['password']}@{db['host']}:{db['port']}/{db['database']}"
    return create_engine(url)

def validate_date_format(date_str):
    if date_str.lower() in ['all', 'none', '']: return True
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def get_compiled_sql(model_name, vars_dict=None):
    vars_arg = f" --vars '{json.dumps(vars_dict)}'" if vars_dict else ""
    cmd = f"dbt compile -q -s {model_name}{vars_arg}"
    try:
        sql = subprocess.check_output(cmd, shell=True, cwd=DBT_PROJECT_DIR, text=True)
        return sql.strip()
    except subprocess.CalledProcessError:
        return None

def get_target_meta(schema, table, col):
    engine = get_engine()
    with engine.connect() as conn:
        res = conn.execute(text(f"SELECT data_type FROM information_schema.columns WHERE table_schema = '{schema}' AND table_name = '{table}' AND column_name = '{col}'")).fetchone()
        if not res: return 'unknown', '%Y-%m-%d'
        col_type = res[0].lower()
        if 'timestamp' in col_type or 'date' in col_type: return 'timestamp', '%Y-%m-%d'
        sample = conn.execute(text(f"SELECT {col} FROM {schema}.{table} WHERE {col} IS NOT NULL LIMIT 1")).fetchone()
        if sample and str(sample[0]).isdigit() and len(str(sample[0])) == 8: return 'yyyymmdd', '%Y%m%d'
        return 'varchar', '%Y-%m-%d'

def audit_runner(full_model_name, date_col, start_date, end_date):
    # 1. 입력값 검증
    if not (validate_date_format(start_date) and validate_date_format(end_date)):
        print(f"🚨 ERROR: 날짜 형식(YYYY-MM-DD)이 잘못되었습니다. (입력값: {start_date}, {end_date})")
        sys.exit(1)

    schema, model = full_model_name.split('.')
    engine = get_engine()
    target_type, date_fmt = get_target_meta(schema, model, date_col)
    
    results_buffer = []

    print(f"\n[*] Target: {full_model_name} | Column: {date_col}")
    print(f"[*] Analyzing metadata and running dbt compile...")

    # [CASE 1] 'all' 모드
    if date_col.lower() == 'all':
        compiled_sql = get_compiled_sql(model)
        query = f"SELECT (SELECT COUNT(*) FROM ({compiled_sql}) as src) as s_cnt, (SELECT COUNT(*) FROM {schema}.{model}) as t_cnt"
        with engine.connect() as conn:
            res = conn.execute(text(query)).fetchone()
            diff = res[0] - res[1]
            results_buffer.append({'date': 'TOTAL', 's_cnt': res[0], 't_cnt': res[1], 'diff': diff, 'query': query})
    
    # [CASE 2] 일단위 루프
    else:
        curr = datetime.strptime(start_date, '%Y-%m-%d')
        end_dt = datetime.strptime(end_date, '%Y-%m-%d')
        while curr <= end_dt:
            interval_start = curr.strftime('%Y-%m-%d 00:00:00')
            interval_end = (curr + timedelta(days=1)).strftime('%Y-%m-%d 00:00:00')
            
            compiled_sql = get_compiled_sql(model, {"data_interval_start": interval_start, "data_interval_end": interval_end})
            target_where = f"{date_col} = '{curr.strftime('%Y%m%d')}'" if target_type == 'yyyymmdd' else f"{date_col} >= '{interval_start}' AND {date_col} < '{interval_end}'"
            
            query = f"WITH s AS (SELECT COUNT(*) as cnt FROM ({compiled_sql}) as src), t AS (SELECT COUNT(*) as cnt FROM {schema}.{model} WHERE {target_where}) SELECT s.cnt, t.cnt FROM s, t"
            
            with engine.connect() as conn:
                res = conn.execute(text(query)).fetchone()
                diff = res[0] - res[1]
                results_buffer.append({'date': curr.strftime('%Y-%m-%d'), 's_cnt': res[0], 't_cnt': res[1], 'diff': diff, 'query': query})
                print(f"    - Processing {curr.strftime('%Y-%m-%d')}... {'[OK]' if diff==0 else '[DIFF]'}")
            
            curr += timedelta(days=1)

    # SUMMARY REPORT PRINT
    print(f"\n{'='*85}")
    print(f" 📊 FINAL INTEGRITY SUMMARY: {full_model_name}")
    print(f"{'='*85}")
    print(f"| {'Date':<10} | {'Source':>15} | {'Target':>15} | {'Diff':>10} | Status")
    print(f"|{'-'*12}|{'-'*17}|{'-'*17}|{'-'*12}|{'-'*10}")
    
    diff_queries = []
    for r in results_buffer:
        status = "✅ OK" if r['diff'] == 0 else "🚨 DIFF"
        print(f"| {r['date']:<10} | {r['s_cnt']:>15,} | {r['t_cnt']:>15,} | {r['diff']:>10,} | {status}")
        if r['diff'] != 0:
            diff_queries.append((r['date'], r['query']))

    if diff_queries:
        print(f"\n{'!'*85}")
        print(f" 🔍 DEBUGGING QUERIES (RUN THESE IN YOUR DB TOOL)")
        print(f"{'!'*85}")
        for d_date, d_query in diff_queries:
            print(f"\n--- [Date: {d_date}] ---")
            print(d_query)
            print("-" * 50)
    else:
        print("\n✨ All data is consistent. Integrity check passed.")

# ==========================================
# 4. CLI Argument Parser 설정
# ==========================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="dbt Integrity Auditor CLI")
    
    # 필수 파라미터
    parser.add_argument("model", help="Full model name (e.g., marts.orders_mart)")
    parser.add_argument("column", help="Date column name or 'all' for total count")
    
    # 선택 파라미터 (all 모드일 경우 생략 가능하도록 설정)
    parser.add_argument("start", nargs='?', default="all", help="Start date (YYYY-MM-DD)")
    parser.add_argument("end", nargs='?', default="all", help="End date (YYYY-MM-DD)")

    args = parser.parse_args()

    # 실행
    audit_runner(args.model, args.column, args.start, args.end)