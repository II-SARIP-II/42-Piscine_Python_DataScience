import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def zoom(filepath: str, x_px: int, y_px: int) -> np.ndarray:
    """
    Load an image, slice a centered region of size (y_px, x_px)
    on one channel, print its new shape and display it with axes.
    """
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    if (
        isinstance(x_px, bool)
        or isinstance(y_px, bool)
        or not isinstance(x_px, int)
        or not isinstance(y_px, int)
    ):
        raise TypeError("x_px and y_px must be integers")
    if x_px <= 0 or y_px <= 0:
        raise ValueError("x_px and y_px must be positive")

    img_load = ft_load(filepath)
    print(img_load)

    h, w = img_load.shape[:2]
    crop_w = min(x_px, w)
    crop_h = min(y_px, h)

    left = (w - crop_w) // 2
    top = (h - crop_h) // 2
    right = left + crop_w
    bottom = top + crop_h

    cropped_img = img_load[top:bottom, left:right, 0:1]
    print(f"New shape after slicing: {cropped_img.shape}")
    print(cropped_img)

    plt.imshow(cropped_img, cmap="gray")
    plt.show()
    return cropped_img


def main() -> None:
    """
    Load animal.jpeg and display the zoomed image.
    """
    try:
        zoom("animal.jpeg", 400, 400)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
