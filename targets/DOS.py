# Elise Elkins - Intentionally Vulnerable Test Program

import sys
import time


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--slow":
        # Simulate a target that takes too long to finish.
        time.sleep(10)
    else:
        print("DOS test program completed.")


if __name__ == "__main__":
    main()
