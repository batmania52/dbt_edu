import json
import sys

try:
    with open('/Users/macbook/projects/edu/edu/target/run_results.json', 'r') as f:
        data = json.load(f)

    summary_list = []
    for result in data.get('results', []):
        if result.get('unique_id', '').startswith('model.'):
            model_name = result['unique_id'].split('.')[-1]
            status = result.get('status')
            affected_rows = result.get('adapter_response', {}).get('rows_affected')

            start_time = None
            end_time = None
            for timing_entry in result.get('timing', []):
                if timing_entry.get('name') == 'execute':
                    start_time = timing_entry.get('started_at')
                    end_time = timing_entry.get('completed_at')
                    break
            
            summary_list.append({
                'model_name': model_name,
                'start_time': start_time,
                'end_time': end_time,
                'affected_rows': affected_rows,
                'status': status
            })
    
    print(json.dumps(summary_list, indent=2))

except FileNotFoundError:
    print("Error: run_results.json not found.", file=sys.stderr)
    sys.exit(1)
except KeyError as e:
    print(f"Error: Missing key in run_results.json: {e}", file=sys.stderr)
    sys.exit(1)
except Exception as e:
    print(f"An unexpected error occurred: {e}", file=sys.stderr)
    sys.exit(1)
