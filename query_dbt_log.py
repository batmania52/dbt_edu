import psycopg2
import json

def query_dbt_log():
    try:
        with open('dbconf.json', 'r') as f:
            db_config = json.load(f)

        conn = psycopg2.connect(
            host=db_config['postgres_remote']['host'],
            port=db_config['postgres_remote']['port'],
            database=db_config['postgres_remote']['database'],
            user=db_config['postgres_remote']['user'],
            password=db_config['postgres_remote']['password']
        )
        cur = conn.cursor()

        cur.execute("""
            SELECT
                dbt_invocation_id,
                model_name,
                status,
                start_time,
                end_time,
                execution_time_seconds,
                rows_affected,
                variables,
                created_at
            FROM admin.dbt_log
            ORDER BY created_at DESC
            LIMIT 10;
        """)

        rows = cur.fetchall()
        columns = [desc[0] for desc in cur.description]

        if rows:
            print("admin.dbt_log 테이블의 최근 10개 항목:")
            for row in rows:
                row_dict = dict(zip(columns, row))
                print(json.dumps(row_dict, indent=2, default=str))
        else:
            print("admin.dbt_log 테이블에 항목이 없습니다.")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"오류: {e}")

if __name__ == "__main__":
    query_dbt_log()