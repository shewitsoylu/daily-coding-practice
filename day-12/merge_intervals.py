"""Day 12: merge overlapping intervals."""


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Return the intervals with all overlaps merged, sorted by start."""
    merged: list[list[int]] = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [
        [1, 6],
        [8, 10],
        [15, 18],
    ]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([[5, 7]]) == [[5, 7]]
    assert merge_intervals([]) == []
    print("All merge-intervals checks passed.")
