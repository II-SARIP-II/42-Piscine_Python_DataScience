import numpy as np


def give_bmi(
    height: list[int | float],
    weight: list[int | float]
) -> list[int | float]:
    """Calcultate the BMI
Params:
    height: list[int | float]
    weight: list[int | float]
Return value:
    list[int | float]
"""
    if not isinstance(height, list) or not isinstance(weight, list):
        raise TypeError("height and weight must be lists")
    if len(height) != len(weight):
        raise ValueError("height and weight lists must have the same length")

    for h, w in zip(height, weight):
        if (
            isinstance(h, bool)
            or isinstance(w, bool)
            or not isinstance(h, (int, float))
            or not isinstance(w, (int, float))
        ):
            raise TypeError("list elements must be int or float")
        if h <= 0 or w <= 0:
            raise ValueError("height and weight must be positive")
    h_arr = np.array(height, dtype=float)
    w_arr = np.array(weight, dtype=float)
    return (w_arr/(h_arr**2)).tolist()


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Return a list of booleans indicating whether each BMI exceeds limit.
    """
    if not isinstance(bmi, list):
        raise TypeError("bmi must be a list")
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError("limit must be a int or float")
    for i in bmi:
        if isinstance(i, bool) or not isinstance(i, (int, float)):
            raise TypeError("list elements must be int or float")
    bmi_arr = np.array(bmi, dtype=float)
    return (bmi_arr > limit).tolist()


def main() -> None:
    """
    Test give_bmi and apply_limit with standard and edge cases.
    """
    try:
        height = [2.71, 1.15]
        weight = [165.3, 38.4]
        bmi = give_bmi(height, weight)
        print(bmi, type(bmi))
        print(apply_limit(bmi, 26))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
