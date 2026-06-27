import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def ft_invert(array) -> np.ndarray:
    """Inverts the color of the image received."""
    try:
        result = array.copy()
        result = 255 - result
        plt.imshow(result)
        plt.title("Figure VIII.2: Invert")
        plt.axis("off")
        plt.show()
        return result
    except Exception as e:
        print(f"Error in ft_invert: {e}")


def ft_red(array) -> np.ndarray:
    """Keeps only the red channel of the image."""
    try:
        result = array.copy()
        result[:, :, 1] = result[:, :, 1] * 0
        result[:, :, 2] = result[:, :, 2] * 0
        plt.imshow(result)
        plt.title("Figure VIII.3: Red")
        plt.axis("off")
        plt.show()
        return result
    except Exception as e:
        print(f"Error in ft_red: {e}")


def ft_green(array) -> np.ndarray:
    """Keeps only the green channel of the image."""
    try:
        result = array.copy()
        result[:, :, 0] = result[:, :, 0] - result[:, :, 0]
        result[:, :, 2] = result[:, :, 2] - result[:, :, 2]
        plt.imshow(result)
        plt.title("Figure VIII.4: Green")
        plt.axis("off")
        plt.show()
        return result
    except Exception as e:
        print(f"Error in ft_green: {e}")


def ft_blue(array) -> np.ndarray:
    """Keeps only the blue channel of the image."""
    try:
        result = array.copy()
        result[:, :, 0] = 0
        result[:, :, 1] = 0
        plt.imshow(result)
        plt.title("Figure VIII.5: Blue")
        plt.axis("off")
        plt.show()
        return result
    except Exception as e:
        print(f"Error in ft_blue: {e}")


def ft_grey(array) -> np.ndarray:
    """Converts the image to greyscale using average of RGB channels."""
    try:
        assert len(array.shape) >= 3, 'Invalid input image'
        grey_img = np.dot(array[..., :3], [0.2989, 0.5870, 0.1140])
        plt.imshow(grey_img, cmap=plt.get_cmap('gray'))
        plt.title("Figure VIII.6: Grey")
        plt.axis("off")
        plt.show()
        return grey_img
    except Exception as e:
        print(f"Error in ft_grey: {e}")


def main():
    """Load landscape.jpg and apply all 5 color filters."""
    try:
        array = ft_load("landscape.jpg")
        assert array.size != 0, "Image not loaded"
        print(array)

        plt.imshow(array)
        plt.title("Figure VIII.1: Original")
        plt.axis("off")
        plt.show()

        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
        print(ft_invert.__doc__)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
