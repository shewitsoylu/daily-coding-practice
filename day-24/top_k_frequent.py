"""Day 24: top K frequent elements."""

from collections import Counter


def top_k_frequent(numbers: list[int], k: int) -> list[int]:
    """Return the k most frequent values, most frequent first."""
    counts = Counter(numbers)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [value for value, _ in ranked[:k]]


if __name__ == "__main__":
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert top_k_frequent([4, 4, 5, 5, 5, 6], 3) == [5, 4, 6]
    assert top_k_frequent([], 0) == []
    print("All top-k-frequent checks passed.")
