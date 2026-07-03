from typing import Any


def callLimit(limit: int):
    """Return a decorator that limits the number of calls to a function
    Args:
        limit: maximum number of times the decorated function can be called
    """
    count = 0

    def callLimiter(function):
        """Wrap the function to enforce the call limit"""

        def limit_function(*args: Any, **kwds: Any):
            """Call the original function if limit not reached,
            else print error"""
            nonlocal count

            if count < limit:
                count += 1
                return function(*args, **kwds)
            else:
                print(f"Error: {function} call too many times")

        return limit_function

    return callLimiter


def main():
    """Test callLimit decorator with two functions"""
    @callLimit(3)
    def f():
        """Print f()."""
        print("f()")

    @callLimit(1)
    def g():
        """Print g()."""
        print("g()")

    for i in range(3):
        f()
        g()


if __name__ == "__main__":
    main()
