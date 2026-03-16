import json
import psycopg2
from psycopg2 import Error

def test_db_connection():
    try:
        with open('dbconf.json', 'r') as f:
            db_config = json.load(f)

        postgres_config = db_config.get('postgres_remote')
        if not postgres_config:
            print("Error: 'postgres_remote' configuration not found in dbconf.json")
            return

        print(f"Attempting to connect to PostgreSQL at {postgres_config['host']}:{postgres_config['port']}...")
        connection = psycopg2.connect(
            user=postgres_config['user'],
            password=postgres_config['password'],
            host=postgres_config['host'],
            port=postgres_config['port'],
            database=postgres_config['database']
        )

        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        print(f"Database connection successful! Query result: {result}")

    except Error as e:
        print(f"Error connecting to PostgreSQL: {e}")
    except FileNotFoundError:
        print("Error: dbconf.json not found.")
    except json.JSONDecodeError:
        print("Error: Invalid JSON in dbconf.json.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if 'connection' in locals() and connection:
            cursor.close()
            connection.close()
            print("PostgreSQL connection closed.")

if __name__ == "__main__":
    test_db_connection()
