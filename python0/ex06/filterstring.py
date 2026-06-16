import sys
from ft_filter import ft_filter


def main():
    """filters words from S that have length greater than N."""
    try:
        args = sys.argv[1:]
        len_args = len(args)
        assert len_args == 2, "the arguments are bad"
        s = args[0]
        assert isinstance(s, str), "the arguments are bad"
        assert args[1].lstrip('-').isdigit(), "the arguments are bad"
        n = int(args[1])
        result = list(ft_filter(lambda w: len(w) > n, s.split(' ')))
        print(result)
    except AssertionError as err:
        print(f"AssertionError: {err}")


if __name__ == "__main__":
    main()
