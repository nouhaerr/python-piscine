from typing import Any


def square(x: int | float) -> int | float:
    """Return the square of x (x * x)"""
    return x * x


def pow(x: int | float) -> int | float:
    """Return x raised to the power of itself (x ** x)"""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return an inner function that applies 'function' repeatedly.
    Each call to inner() applies function to the result of the previous call.
    Starting value is x
    """
    count = x

    def inner() -> float:
        """Apply the stored function to the current count and return result"""
        nonlocal count
        count = function(count)
        return count

    return inner


def main():
    """Test outer/inner with square and pow functions"""
    my_counter = outer(3, square)
    print(my_counter())
    print(my_counter())
    print(my_counter())
    print("---")
    another_counter = outer(1.5, pow)
    print(another_counter())
    print(another_counter())
    print(another_counter())


if __name__ == "__main__":
    main()
