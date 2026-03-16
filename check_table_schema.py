import psycopg2
import json

def check_table_schema():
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

        schema_name = 'admin'
        table_name = 'dbt_log'

        cur.execute(f"""
            SELECT column_name, data_type, is_nullable, column_default
            FROM information_schema.columns
            WHERE table_schema = '{schema_name}' AND table_name = '{table_name}'
            ORDER BY ordinal_position;
        """)

        columns = cur.fetchall()

        if columns:
            print(f"Schema for {schema_name}.{table_name}:")
            for col in columns:
                print(f"  Column: {col[0]}, Type: {col[1]}, Nullable: {col[2]}, Default: {col[3]}")
        else:
            print(f"Table {schema_name}.{table_name} not found or has no columns.")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_table_schema()
