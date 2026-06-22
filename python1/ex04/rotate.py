import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def zoom_image(arr: np.ndarray) -> np.ndarray:
    """Zoom into center of image, return 400x400 greyscale slice."""
    h, w = arr.shape[0], arr.shape[1]
    cy, cx = h // 2, w // 2
    return arr[cy - 200:cy + 200, cx - 200:cx + 200, :1]


def ft_transpose(arr: np.ndarray) -> np.ndarray:
    """Manually transpose a 2D numpy array (rows become columns)."""
    rows, cols = arr.shape[0], arr.shape[1]
    result = np.empty((cols, rows), dtype=arr.dtype)
    for i in range(rows):
        for j in range(cols):
            result[j][i] = arr[i][j]
    return result


def main():
    """Load animal.jpeg, zoom, transpose and display it."""
    try:
        arr = ft_load("animal.jpeg")
        zoomed = zoom_image(arr)
        print(f"The shape of image is: {zoomed.shape}")
        print(zoomed)
        squeezed = zoomed[:, :, 0]
        transposed = ft_transpose(squeezed)
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)
        plt.imshow(transposed, cmap="gray")
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
