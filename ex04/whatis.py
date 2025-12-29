import sys


def check_parity():
    args = sys.argv[1:]
    if not args:
        return

    assert len(args) == 1, "more than one argument is provided"
    assert args[0].lstrip('-').isdigit(), "argument is not an integer"

    number = int(args[0])
    if number % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")


if __name__ == "__main__":
    try:
        check_parity()
    except AssertionError as e:
        print(f"AssertionError: {e}")
