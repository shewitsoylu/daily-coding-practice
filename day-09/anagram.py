"""Day 9: Anagram check.

Check whether two strings are anagrams of each other.
"""


def is_anagram(first: str, second: str) -> bool:
    clean = lambda text: sorted(text.lower().replace(" ", ""))
    return clean(first) == clean(second)


def main() -> None:
    print(is_anagram("listen", "silent"))
    print(is_anagram("hello", "world"))


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert not is_anagram("hello", "world")
    assert is_anagram("", "")
    main()
