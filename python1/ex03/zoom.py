import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def zoom_image(arr: np.ndarray) -> np.ndarray:
    """Zoom into the center of the image
        by slicing a 400x400 greyscale area."""
    h, w = arr.shape[0], arr.shape[1]
    cy, cx = h // 2, w // 2
    zoomed = arr[cy - 200:cy + 200, cx - 200:cx + 200, :1]
    return zoomed


def main():
    """Load animal.jpeg, print info, zoom and display it."""
    try:
        arr = ft_load("animal.jpeg")
        print(arr)
        zoomed = zoom_image(arr)
        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)
        plt.imshow(zoomed[:, :, 0], cmap="gray")
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
