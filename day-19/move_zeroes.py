"""Day 19: move zeroes to the end, preserving order."""


def move_zeroes(numbers: list[int]) -> list[int]:
    """Return a new list with non-zero values first, in original order."""
    non_zero = [value for value in numbers if value != 0]
    return non_zero + [0] * (len(numbers) - len(non_zero))


if __name__ == "__main__":
    assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert move_zeroes([0]) == [0]
    assert move_zeroes([1, 2, 3]) == [1, 2, 3]
    assert move_zeroes([]) == []
    print("All move-zeroes checks passed.")
