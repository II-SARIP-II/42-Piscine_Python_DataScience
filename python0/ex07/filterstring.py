import sys


def filter_string() -> None:
    """
    Filter and print words from argv[1] longer than argv[2].
    """
    if len(sys.argv) != 3:
        raise AssertionError("the arguments are bad")
    try:
        txt = sys.argv[1]
        num = int(sys.argv[2])
    except ValueError:
        raise AssertionError("the arguments are bad")
    if not all(c.isalnum() or c == " " for c in txt):
        raise AssertionError("the arguments are bad")
    new_lst = [w for w in txt.split(" ") if (lambda x: len(x) > num)(w)]
    print(new_lst)


def main() -> None:
    """Main function that runs the word length filter."""
    try:
        filter_string()
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
