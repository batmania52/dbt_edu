import json
import psycopg2
from psycopg2 import Error
import os
import sys # Import sys module

def execute_sql_script(sql_file_path, db_config_path='dbconf.json'):
    connection = None
    try:
        with open(db_config_path, 'r') as f:
            db_config = json.load(f)

        postgres_config = db_config.get('postgres_remote')
        if not postgres_config:
            print("Error: 'postgres_remote' configuration not found in dbconf.json")
            return

        print(f"Connecting to PostgreSQL at {postgres_config['host']}:{postgres_config['port']}...")
        connection = psycopg2.connect(
            user=postgres_config['user'],
            password=postgres_config['password'],
            host=postgres_config['host'],
            port=postgres_config['port'],
            database=postgres_config['database']
        )
        connection.autocommit = True # Ensure DDL statements are committed immediately

        cursor = connection.cursor()

        with open(sql_file_path, 'r') as f:
            sql_script = f.read()

        print(f"Executing SQL script: {sql_file_path}")
        cursor.execute(sql_script)
        print("SQL script executed successfully.")

    except Error as e:
        print(f"Error executing SQL script: {e}")
    except FileNotFoundError:
        print(f"Error: {sql_file_path} or {db_config_path} not found.")
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {db_config_path}.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if connection:
            cursor.close()
            connection.close()
            print("PostgreSQL connection closed.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python execute_sql_script.py <sql_file_path>")
        sys.exit(1)
    
    sql_file_to_execute = sys.argv[1]
    script_dir = os.path.dirname(os.path.abspath(__file__))
    db_config_file = os.path.join(script_dir, 'dbconf.json')
    execute_sql_script(sql_file_to_execute, db_config_file)
