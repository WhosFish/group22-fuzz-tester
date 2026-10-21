# Group 22 Fuzz Tester

## Project Overview

This project is a Python-based fuzz tester that generates unexpected or malformed inputs to identify crashes, timeouts, assertion failures, and other unexpected behavior in target programs. The project demonstrates the basic fuzzing process through input mutation, target execution, failure detection, and result reporting.

The fuzzer will be tested against intentionally vulnerable programs included in the `targets` folder.

## Project Structure

```text
group22-fuzz-tester/
├── src/
│   ├── fuzzer.py
│   ├── mutator.py
│   ├── executor.py
│   ├── detector.py
│   └── reporter.py
├── targets/
│   ├── memory_bug.py
│   ├── input_validation.py
│   ├── DOS.py
│   └── assertion_failure.py
├── samples/
│   └── seed_input.py
├── results/
├── tests/
│   ├── test_fuzzer.py
│   └── test_fuzzer_integration.py
├── requirements.txt
└── README.md
```

## Main Components

- `mutator.py`: Generates modified inputs for testing.
- `executor.py`: Runs target programs with generated inputs.
- `detector.py`: Identifies crashes, timeouts, and normal executions.
- `reporter.py`: Records and reports testing results.
- `fuzzer.py`: Connects the project components and controls the fuzzing process.
- `targets/`: Contains intentionally vulnerable programs used to test the fuzzer.
- `tests/`: Contains unit and integration tests.
- `results/`: Stores generated JSON reports.

## Team Responsibilities

All team members contribute to the overall fuzz tester and integration.

- Person 1: Input mutation + memory safety target
- Person 2: Target execution + input validation target
- Person 3: Failure detection + DOS target
- Person 4: Reporting + assertion failure target

## Requirements

- Python 3

Install any required packages with:

```bash
pip install -r requirements.txt
```

## Running the Tests

Run the following command from the project root directory:

```bash
python -m unittest discover -s tests -v
```

If all tests pass, the output will end with:

```text
OK
```

## Running the Fuzzer

After the project components have been integrated, run the main program with:

```bash
python src/fuzzer.py
```

## Testing Individual Targets

Run these commands from the project root to test each target independently.

Input validation:

```bash
python3 -c 'from src.fuzzer import run_fuzzer; run_fuzzer("targets/input_validation.py", seed_input=b"25", iterations=10, report_filename="results/input_validation_report.json")'
```

Memory bug:

```bash
python3 -c 'from src.fuzzer import run_fuzzer; run_fuzzer("targets/memory_bug.py", seed_input=b"A"*100, iterations=5, report_filename="results/memory_bug_report.json")'
```

Assertion failure:

```bash
python3 -c 'from src.fuzzer import run_fuzzer; run_fuzzer("targets/assertion_failure.py", seed_input=b"DDDDDDDDDD", iterations=5, report_filename="results/assertion_failure_report.json")'
```

Denial of service (DOS) timeout:

```bash
python3 -c 'from src.fuzzer import run_fuzzer; run_fuzzer("targets/DOS.py", seed_input=b"test", iterations=2, timeout=1, target_args=["--slow"], report_filename="results/dos_timeout_report.json")'
```

## Failure Classifications

- NORMAL: The target completed successfully with exit code 0.

- CRASH: The target terminated with a nonzero exit code.

- TIMEOUT: The target exceeded the configured execution time limit.

Timeouts take priority over nonzero exit-code classification when determining the failure type.

## Results and Reports

Each execution produces a result entry containing information such as the target program, mutated input, iteration number, failure classification, exit code, and error output.

Reports are saved as JSON files in results/. When a report file already exists, new results are appended to its existing entries. Use a different report filename for separate test runs if you want to keep their results separate.

## Expected Results

The completed fuzzer should be able to:

- Generate mutated test inputs
- Execute target programs
- Detect crashes and timeouts
- Save and report failure information
- Test intentionally vulnerable sample programs

Note: The included memory-bug target simulates a memory-boundary error in Python; it does not demonstrate native memory corruption.