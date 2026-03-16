import json
import sys

try:
    with open('/Users/macbook/projects/edu/edu/target/run_results.json', 'r') as f:
        data = json.load(f)
    affected_rows = None
    for result in data['results']:
        if result.get('unique_id') == 'model.edu.stg_order':
            affected_rows = result['adapter_response']['rows_affected']
            break
    print(f'stg_order 모델의 affected_rows: {affected_rows}')
except FileNotFoundError:
    print("Error: run_results.json not found.", file=sys.stderr)
    sys.exit(1)
except KeyError as e:
    print(f"Error: Missing key in run_results.json: {e}", file=sys.stderr)
    sys.exit(1)
except Exception as e:
    print(f"An unexpected error occurred: {e}", file=sys.stderr)
    sys.exit(1)
