# ─── STATIC METHODS ───────────────────────────────────────────────────────────
# In exercise 01, we saw @classmethod — it receives 'cls' (the class).
# Now we need @staticmethod — it receives NOTHING automatically.
#
# COMPARISON of method types:
#
#   Regular method:   def greet(self)         → needs an instance (object)
#   Class method:     def greet(cls)          → needs the class, not instance
#   Static method:    def greet()             → needs NEITHER, called on class
#
# @staticmethod is perfect here because dot_product / add_vec / sous_vec
# don't need access to any instance data — they just take two vectors
# and compute a result.
#
# This is why the tester can call:
#   calculator.dotproduct(a, b)   ← no object created!
# instead of:
#   c = calculator()
#   c.dotproduct(a, b)


class calculator:
    """A calculator for vector-vector operations using static methods.

    Methods can be called directly on the class without creating an instance.
    """

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Compute and print the dot product of two vectors.

        Dot product: sum of element-wise products.
        Example: [5,10,2] · [2,4,3] = (5*2) + (10*4) + (2*3) = 10+40+6 = 56
        """
        # zip(V1, V2) pairs up elements by position:
        #   zip([5,10,2], [2,4,3]) → (5,2), (10,4), (2,3)
        # Then we multiply each pair and sum them all.
        result = sum(x * y for x, y in zip(V1, V2))
        print(f"Dot product is: {result}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Add two vectors element-wise and print the result.

        Example: [5,10,2] + [2,4,3] = [7.0, 14.0, 5.0]
        """
        # We convert each result to float() so output shows 7.0 not 7
        result = [float(x + y) for x, y in zip(V1, V2)]
        print(f"Add Vector is : {result}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Subtract two vectors element-wise and print the result.

        Example: [5,10,2] - [2,4,3] = [3.0, 6.0, -1.0]
        """
        result = [float(x - y) for x, y in zip(V1, V2)]
        print(f"Sous Vector is: {result}")


def main():
    """Test the vector-vector calculator static methods."""
    a = [5, 10, 2]
    b = [2, 4, 3]

    # Notice: we call these directly on the CLASS, not on an instance!
    calculator.dotproduct(a, b)   # 5*2 + 10*4 + 2*3 = 56
    calculator.add_vec(a, b)      # [7.0, 14.0, 5.0]
    calculator.sous_vec(a, b)     # [3.0, 6.0, -1.0]


if __name__ == "__main__":
    main()
