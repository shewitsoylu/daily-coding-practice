"""Day 22: longest substring without repeating characters."""


def longest_unique_substring(text: str) -> int:
    """Return the length of the longest substring with all distinct chars."""
    last_seen: dict[str, int] = {}
    start = 0
    best = 0
    for index, char in enumerate(text):
        if char in last_seen and last_seen[char] >= start:
            start = last_seen[char] + 1
        last_seen[char] = index
        best = max(best, index - start + 1)
    return best


if __name__ == "__main__":
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0
    print("All longest-unique-substring checks passed.")
