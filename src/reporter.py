#Kaya Smith - Results and Reporting
import json
import os

def generate_report(target_program, input_data, iteration, failure_type, exit_code, error_output, filename="fuzzer_report.json"):

    report_entry = {
        "target_program": target_program,
        "input_data": input_data,
        "iteration": iteration,
        "failure_type": failure_type,
        "exit_code": exit_code,
        "error_output": error_output
    }

    if os.path.exists(filename):
        with open(filename, 'r') as f:
            try: 
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
    else: 
        data = []

    data.append(report_entry)

    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

    return report_entry
#Kaya - Results and Reporting
