import sys


def what_is(x: int) -> None:
    if (x % 2 == 0):
        print("I'm Even.")
    else:
        print("I'm Odd.")


def main():
    try:
        args = sys.argv[1:]
        len_args = len(args)
        assert len_args < 2, "more than 1 argument provided"
        if len_args == 0:
            return
        assert args[0].lstrip('-').isdigit(), "argument is not an integer"
        what_is(int(args[0]))
    except AssertionError as err:
        print(f"AssertionError: {err}")


if __name__ == "__main__":
    main()
