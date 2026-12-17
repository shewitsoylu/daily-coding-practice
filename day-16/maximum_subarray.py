"""Day 16: maximum subarray sum (Kadane's algorithm)."""


def max_subarray(numbers: list[int]) -> int:
    """Return the largest sum of any contiguous non-empty subarray."""
    if not numbers:
        raise ValueError("numbers must not be empty")

    best = current = numbers[0]
    for value in numbers[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


if __name__ == "__main__":
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-3, -1, -2]) == -1
    print("All maximum-subarray checks passed.")
