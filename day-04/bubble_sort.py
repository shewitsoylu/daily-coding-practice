"""Day 4: Bubble sort.

Sort a list of numbers in ascending order with bubble sort.
"""


def bubble_sort(nums: list[int]) -> list[int]:
    result = list(nums)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    print(bubble_sort([5, 2, 9, 1, 7, 3]))


if __name__ == "__main__":
    assert bubble_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([2, 2, 1]) == [1, 2, 2]
    main()
