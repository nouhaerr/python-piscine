import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Print shape of 2D array and return a sliced version of it."""
    try:
        arr = np.array(family)
        assert arr.ndim == 2, "Input must be a 2D list"
        print(f"My shape is : {arr.shape}")
        sliced = arr[start:end]
        print(f"My new shape is : {sliced.shape}")
        return sliced.tolist()
    except Exception as e:
        print(f"Error: {e}")
        return []


def main():
    """Test slice_me function with 2D array"""
    family = [
        [1.80, 78.4],
        [2.15, 102.7],
        [2.10, 98.5],
        [1.88, 75.2]
    ]

    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))


if __name__ == "__main__":
    main()
