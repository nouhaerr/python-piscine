import numpy as np


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Calculate BMI from height and weight lists.
    BMI= weight/height^2. """
    try:
        h = np.array(height)
        w = np.array(weight)
        assert h.shape == w.shape, "Lists must have the same size"
        assert all(isinstance(x, (int, float))
                   for x in height + weight), "Values must be int or float"
        assert (h > 0).all() and (w > 0).all(), \
            "Height and weight must be positive"
        return [float(x) for x in w / h ** 2]
    except Exception as e:
        print(f"Error: {e}")
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return a list of booleans: True if bmi value is above the limit. """
    try:
        arr = np.array(bmi)
        return [bool(x) for x in arr > limit]
    except Exception as e:
        print(f"Error: {e}")
        return []


def main():
    """Test give_bmi and apply_limit functions"""
    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    bmi = give_bmi(height, weight)

    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))


if __name__ == "__main__":
    main()
