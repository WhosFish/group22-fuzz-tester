# Elise Elkins - Failure/Crash Detection

def detect_failure(return_code, timed_out):
    """Determine whether a target program crashed, timed out, or ran normally."""

    if timed_out:
        return "TIMEOUT"

    if return_code != 0:
        return "CRASH"

    return "NORMAL"
