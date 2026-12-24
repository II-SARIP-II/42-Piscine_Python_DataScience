from pathlib import Path
import numpy as np
from PIL import Image, UnidentifiedImageError


def ft_load(path: str) -> np.ndarray:
    """Load image from path and print the shape and return the array
    of the pixels in RGB"""
    if not isinstance(path, str):
        raise TypeError("path must be a string")
    img_path = Path(path)
    if not img_path.exists():
        raise FileNotFoundError("the file does not exist")
    if not img_path.is_file():
        raise ValueError("not a image")

    try:
        with Image.open(img_path) as img:
            px = img.convert("RGB")
            px_arr = np.array(px)
    except UnidentifiedImageError as e:
        raise ValueError(f"Invalid image file: {path}") from e
    print("The shape of image is:", px_arr.shape)
    return px_arr


def main() -> None:
    """
    Test ft_load function.
    """
    try:
        print(ft_load("landscape.jpg"))
        print(ft_load("animal.jpeg"))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
