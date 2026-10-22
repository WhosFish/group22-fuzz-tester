# Yan Tong - Intentionally Vulnerable Test Program

import sys

def process_input(data: bytes) -> bytearray:
    buffer = bytearray(16)

    for index, value in enumerate(data):
        buffer[index] = value

    return buffer


def main():
    data = sys.stdin.buffer.read()
    process_input(data)
    print("Input processed successfully.")


if __name__ == "__main__":
    main()
