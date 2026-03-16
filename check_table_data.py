import json
import psycopg2
from psycopg2 import Error
import os

def check_table_data(table_name, db_config_path='dbconf.json'):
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
        cursor = connection.cursor()

        query = f"SELECT COUNT(*) FROM {table_name};"
        print(f"Executing query: {query}")
        cursor.execute(query)
        count = cursor.fetchone()[0]
        print(f"Count of rows in {table_name}: {count}")

    except Error as e:
        print(f"Error checking table data: {e}")
    except FileNotFoundError:
        print(f"Error: {db_config_path} not found.")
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
    script_dir = os.path.dirname(os.path.abspath(__file__))
    db_config_file = os.path.join(script_dir, 'dbconf.json')
    check_table_data('stg.stg_test002', db_config_file)
