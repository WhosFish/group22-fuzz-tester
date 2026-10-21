# Main Fuzzer - Component Integration


# Vivian Brockman - Main Fuzzer Integration

import sys
from pathlib import Path

# Allow execution with: python src/fuzzer.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.mutator import mutate
from src.executor import execute_target
from src.detector import detect_failure
from src.reporter import generate_report
from samples.seed_input import TARGET_SEEDS


def run_fuzzer(target_path, seed_input=b"25", iterations=100, timeout=3, target_args=None, report_filename="results/fuzzer_report.json"):
    """Mutate inputs, execute a target, and report the results."""

    if not isinstance(seed_input, bytes):
        raise TypeError("Seed input must be bytes.")

    if iterations < 1:
        raise ValueError("Iterations must be at least 1.")

    results = []

    for iteration in range(1, iterations + 1):
        mutated_input = mutate(seed_input)

        # Convert bytes to text for the subprocess executor.
        test_input = mutated_input.decode("utf-8", errors="replace")

        execution = execute_target(
            target_path,
            test_input,
            timeout=timeout,
            target_args=target_args
        )

        failure_type = detect_failure(
            execution["exit_code"],
            execution["timed_out"]
        )

        if failure_type != "NORMAL":
            report = generate_report(
                target_program=target_path,
                input_data=test_input,
                iteration=iteration,
                failure_type=failure_type,
                exit_code=execution["exit_code"],
                error_output=execution["stderr"],
                filename="fuzzer_report.json"
            )
            results.append(report)

        print(
            f"Iteration {iteration}: "
            f"{failure_type} "
            f"(exit code: {execution['exit_code']})"
        )

    return results


if __name__ == "__main__":
    for target_path, seed in TARGET_SEEDS.items():
        print(f"\n--- Fuzzing {target_path} ---")

        target_args = (
            ["--slow"] if target_path == "targets/DOS.py" else None
        )
    
        run_fuzzer(
            target_path=target_path,
            seed_input=seed,
            iterations=10,
            timeout=3,
            target_args=target_args
        )