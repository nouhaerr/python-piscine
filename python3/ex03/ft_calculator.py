class calculator:
    """A calculator that performs scalar operations on a vector (list of floats).

    Supports addition, multiplication, subtraction, and division
    of every element in the vector by a scalar number.
    """

    def __init__(self, lst: list[float]):
        """Store the list of floats as the vector to operate on."""
        # We store a COPY of the list with list() so we don't accidentally
        # modify the original list that was passed in.
        self.lst = list(lst)

    def __add__(self, scalar) -> None:
        """Add a scalar to every element in the vector and print the result."""
        # List comprehension: a compact way to build a new list.
        # [x + scalar for x in self.lst] means:
        #   "for each value x in self.lst, compute x + scalar,
        #    collect all results into a new list"
        self.lst = [x + scalar for x in self.lst]
        print(self.lst)

    def __mul__(self, scalar) -> None:
        """Multiply every element in the vector by a scalar and print."""
        self.lst = [x * scalar for x in self.lst]
        print(self.lst)

    def __sub__(self, scalar) -> None:
        """Subtract a scalar from every element in the vector and print."""
        self.lst = [x - scalar for x in self.lst]
        print(self.lst)

    def __truediv__(self, scalar) -> None:
        """Divide every element in the vector by a scalar and print.
        Raises ZeroDivisionError if scalar is 0.
        """
        try:
            self.lst = [x / scalar for x in self.lst]
            print(self.lst)
        except ZeroDivisionError:
            print("Error: division by zero")


def main():
    """Test the calculator class with various vector-scalar operations."""
    v1 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v1 + 5       # Calls v1.__add__(5)
    print("---")

    v2 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v2 * 5       # Calls v2.__mul__(5)
    print("---")

    v3 = calculator([10.0, 15.0, 20.0])
    v3 - 5       # Calls v3.__sub__(5)   → modifies v3.lst in place
    v3 / 5       # Calls v3.__truediv__(5) → divides the ALREADY-subtracted lst


if __name__ == "__main__":
    main()
