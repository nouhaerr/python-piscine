import sys
import string


def ft_count(text: str) -> None:
    """Counts the number of upper case letters,
        lower case letters, punctuation marks,
        spaces and digits in a given text."""
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    digit = sum(1 for c in text if c.isdigit())
    space = sum(1 for c in text if c == ' ' or c == '\n')
    punctuation = sum(1 for c in text if c in string.punctuation)
    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{space} spaces")
    print(f"{digit} digits")


def main():
    """reads one string argument and counts its character types"""
    try:
        args = sys.argv[1:]
        len_args = len(args)
        assert len_args < 2, "more than 1 argument provided"
        if len_args == 0:
            text = input("What is the text to count?\n") + '\n'
        else:
            text = args[0]
        ft_count(text)
    except AssertionError as err:
        print(f"AssertionError: {err}")


if __name__ == "__main__":
    main()
