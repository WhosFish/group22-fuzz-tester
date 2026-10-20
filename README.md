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
│   └── test_fuzzer.py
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

## Expected Results

The completed fuzzer should be able to:

- Generate mutated test inputs
- Execute target programs
- Detect crashes and timeouts
- Save and report failure information
- Test intentionally vulnerable sample programs
