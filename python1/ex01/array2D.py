import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """
    Print the shape of a 2D list, slice it from start to end,
    print the new shape and return the truncated list.
    """
    if (
        not isinstance(family, list)
        or not family
        or not all(isinstance(row, list) for row in family)
    ):
        raise TypeError("family must be a non-empty 2D list")
    if (
        isinstance(start, bool)
        or isinstance(end, bool)
        or not isinstance(start, int)
        or not isinstance(end, int)
    ):
        raise TypeError("start and end must be integers")

    row_len = len(family[0])
    if any(len(row) != row_len for row in family):
        raise ValueError("all rows in family must have the same length")

    f_arr = np.array(family)
    if f_arr.ndim != 2:
        raise ValueError("family must be a 2D array")

    print(f"My shape is : {f_arr.shape}")
    new_arr = f_arr[start:end]
    print(f"My new shape is : {new_arr.shape}")
    return new_arr.tolist()


def main() -> None:
    """
    Test slice_me function.
    """
    try:
        family = [
            [1.80, 78.4],
            [2.15, 102.7],
            [2.10, 98.5],
            [1.88, 75.2]
        ]
        print(slice_me(family, 0, 2))
        print(slice_me(family, 1, -2))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
