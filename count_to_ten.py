"""Return or print the numbers one through ten."""


def count_to_ten() -> list[int]:
    """Return the integers from 1 through 10, inclusive."""
    return list(range(1, 11))


if __name__ == "__main__":
    for number in count_to_ten():
        print(number)
