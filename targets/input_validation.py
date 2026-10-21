# PERSON 2 - Intentionally Vulnerable Test Program


def process_age(user_input):
    """
    Intentionally vulnerable input validation program.
    """
    age = int(user_input)

    if age >= 18:
        print("Access granted.")
    else:
        print("Access denied.")


if __name__ == "__main__":
    user_input = input()
    process_age(user_input)
