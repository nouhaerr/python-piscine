import numpy as np
import matplotlib.pyplot as plt
from PIL import Image


def ft_invert(array) -> np.ndarray:
    """Inverts the color of the image received."""
    result = array.copy()
    result = 255 - result          # = et -
    Image.fromarray(result).show()
    return result


def ft_red(array) -> np.ndarray:
    """Keeps only the red channel of the image."""
    result = array.copy()
    result[:, :, 1] = result[:, :, 1] * 0   # = et *
    result[:, :, 2] = result[:, :, 2] * 0   # = et *
    Image.fromarray(result).show()
    return result


def ft_green(array) -> np.ndarray:
    """Keeps only the green channel of the image."""
    result = array.copy()
    result[:, :, 0] = result[:, :, 0] - result[:, :, 0]  # = et -
    result[:, :, 2] = result[:, :, 2] - result[:, :, 2]  # = et -
    Image.fromarray(result).show()
    return result


def ft_blue(array) -> np.ndarray:
    """Keeps only the blue channel of the image."""
    result = array.copy()
    result[:, :, 0] = 0    # =
    result[:, :, 1] = 0    # =
    Image.fromarray(result).show()
    return result


def ft_grey(array) -> np.ndarray:
    """Converts the image to greyscale using average of RGB channels."""
    result = array.copy().astype(float)
    grey_array = np.mean(result, axis=2, keepdims=True)    
    grey = np.squeeze(grey_array, axis=2)
    Image.fromarray(grey.astype(np.uint8)).show()
    return grey.astype(np.uint8)


# def main():
#     """Load landscape.jpg and display all 5 color filters."""
#     try:
#         from load_image import ft_load
#         array = ft_load("landscape.jpg")
#         assert array.size != 0, "Image not loaded"
#         print(array)

#         filters = {
#             "Original": array,
#             "Invert": ft_invert(array),
#             "Red": ft_red(array),
#             "Green": ft_green(array),
#             "Blue": ft_blue(array),
#             "Grey": ft_grey(array),
#         }

#         fig, axes = plt.subplots(2, 3, figsize=(12, 8))
#         for ax, (title, img) in zip(axes.flat, filters.items()):
#             ax.imshow(img)
#             ax.set_title(title)
#             ax.axis("off")
#         plt.tight_layout()
#         plt.show()

#         print(ft_invert.__doc__)
#     except Exception as e:
#         print(f"Error: {e}")


# if __name__ == "__main__":
#     main()
