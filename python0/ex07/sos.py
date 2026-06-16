import sys


def encode_morse(text: str, morse_map: dict) -> str:
    """Encodes a string into Morse Code"""
    return "".join(morse_map[c.upper()] for c in text).strip()


def main():
    """reads one string and encodes it into Morse Code"""
    try:
        NESTED_MORSE = {
            " ": "/ ",
            "A": ".- ", "B": "-... ", "C": "-.-. ", "D": "-.. ",
            "E": ". ", "F": "..-. ", "G": "--. ", "H": ".... ",
            "I": ".. ", "J": ".--- ", "K": "-.- ", "L": ".-.. ",
            "M": "-- ", "N": "-. ", "O": "--- ", "P": ".--. ",
            "Q": "--.- ", "R": ".-. ", "S": "... ", "T": "- ",
            "U": "..- ", "V": "...- ", "W": ".-- ", "X": "-..- ",
            "Y": "-.-- ", "Z": "--.. ",
            "0": "----- ", "1": ".---- ", "2": "..--- ", "3": "...-- ",
            "4": "....- ", "5": "..... ", "6": "-.... ", "7": "--... ",
            "8": "---.. ", "9": "----. ",
        }
        args = sys.argv[1:]
        assert len(args) == 1, "the arguments are bad"
        text = args[0]
        assert all(
            c.upper() in NESTED_MORSE for c in text
        ), "the arguments are bad"
        print(encode_morse(text, NESTED_MORSE))
    except AssertionError as err:
        print(f"AssertionError: {err}")


if __name__ == "__main__":
    main()
