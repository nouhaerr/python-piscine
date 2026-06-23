import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """Load a JPG/JPEG image and return its RGB pixel array."""
    try:
        assert path.lower().endswith(('.jpg', '.jpeg')), \
            "Only JPG/JPEG format is supported"
        img = Image.open(path).convert("RGB")
        arr = np.array(img)
        print(f"The shape of image is: {arr.shape}")
        return arr
    except AssertionError as e:
        print(f"Error: {e}")
    except FileNotFoundError:
        print(f"Error: File '{path}' not found")
    except Exception as e:
        print(f"Error: {e}")
    return np.array([])


def main():
    """Test ft_load with a landscape image"""
    print(ft_load("landscape.jpg"))


if __name__ == "__main__":
    main()
