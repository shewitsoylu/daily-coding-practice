"""Day 23: product of array except self (no division)."""


def product_except_self(numbers: list[int]) -> list[int]:
    """Return a list where each entry is the product of all others."""
    result = [1] * len(numbers)
    prefix = 1
    for index, value in enumerate(numbers):
        result[index] = prefix
        prefix *= value
    suffix = 1
    for index in range(len(numbers) - 1, -1, -1):
        result[index] *= suffix
        suffix *= numbers[index]
    return result


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert product_except_self([2]) == [1]
    assert product_except_self([]) == []
    print("All product-except-self checks passed.")
