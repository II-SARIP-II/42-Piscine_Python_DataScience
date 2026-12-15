from typing import Any


def NULL_not_found(object: Any) -> int:
    obj_type = type(object)

    if object is None:
        print(f"Nothing: {object} {obj_type}")
    elif isinstance(object, float) and object != object:
        print(f"Cheese: {object} {obj_type}")
    elif isinstance(object, bool) and object is False:
        print(f"Fake: {object} {obj_type}")
    elif isinstance(object, int) and object == 0:
        print(f"Zero: {object} {obj_type}")
    elif isinstance(object, str) and len(object) == 0:
        print(f"Empty: {obj_type}")
    else:
        print("Type not Found")
        return 1

    return 0


Nothing = None
Garlic = float("NaN")
Zero = 0
Empty = ""
Fake = False

NULL_not_found(Nothing)
NULL_not_found(Garlic)
NULL_not_found(Zero)
NULL_not_found(Empty)
NULL_not_found(Fake)
print(NULL_not_found("Brian"))
