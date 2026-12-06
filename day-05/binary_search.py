"""Day 5: Binary search.

Find the index of a target in a sorted list, or -1 if not found.
"""


def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    print(binary_search([1, 3, 5, 7, 9, 11], 7))
    print(binary_search([1, 3, 5, 7, 9, 11], 4))


if __name__ == "__main__":
    assert binary_search([1, 3, 5, 7, 9, 11], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11], 11) == 5
    assert binary_search([1, 3, 5, 7, 9, 11], 4) == -1
    assert binary_search([], 1) == -1
    main()
