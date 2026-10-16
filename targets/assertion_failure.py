# Kaya Smith - Intentionally Vulnerable Test Program

import sys

def parse_user_command(command_input):
    internal_state = 10

    for char in command_input: 
        if char == 'A':
            internal_state += 1
        elif char == 'D':
            internal_state -= 5
        elif char == 'X':
            internal_state = 0

#Assertion Failure
#Assume the state will never be negative but by sending too many 'D's it can be done
    assert internal_state >= 0, f"Critical State Violation: internal_state dropped to {internal_state}"

    print(f"Command processed successfully. Final state: {internal_state}")

if __name__ == "__main__": 
    try:
        fuzzer_data = sys.stdin.read().strip()
        if not fuzzer.data:
            sys.exit(0)

        parse_user_command(fuzzer.data)

    except Exception as e: 
        if isinstance(e, AssertionError):
            raise
        sys.exit(0)