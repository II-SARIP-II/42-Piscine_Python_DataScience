def ft_filter(function, iterable):
    """filter(function or None, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function is None:
        for item in iterable:
            if item:
                yield item
    else:
        for item in iterable:
            if function(item):
                yield item


def main() -> None:
    """Run basic checks on ft_filter."""
    try:
        print(list(ft_filter(None, [0, 1, "", "hi", False, True])))
        print(ft_filter.__doc__ == filter.__doc__)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
