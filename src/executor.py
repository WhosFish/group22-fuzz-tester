# Vivian Brockman - Target Program Execution


import subprocess
import sys


def execute_target(target_path, test_input, timeout=3, target_args=None):
    """
    Run a Python target program and collect its results.
    """

    command = [sys.executable, target_path]

    if target_args:
        command.extend(target_args)

    try:
        result = subprocess.run(
            command,
            input=test_input,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout
        )

        return {
            "exit_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "timed_out": False
        }

    except subprocess.TimeoutExpired as error:
        return {
            "exit_code": None,
            "stdout": (
                error.stdout.decode(errors="replace")
                if isinstance(error.stdout, bytes)
                else (error.stdout or "")
            ),
            "stderr": (
                error.stderr.decode(errors="replace")
                if isinstance(error.stderr, bytes)
                else (error.stderr or "")
            ),
            "timed_out": True
        }

    except OSError as error:
        return {
            "exit_code": None,
            "stdout": "",
            "stderr": str(error),
            "timed_out": False
        }
