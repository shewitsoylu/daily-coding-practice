"""Day 8: Word frequency.

Count how often each word appears in a piece of text.
"""


def word_frequency(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:\"")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def main() -> None:
    print(word_frequency("the cat sat on the mat"))


if __name__ == "__main__":
    assert word_frequency("the cat sat on the mat") == {"the": 2, "cat": 1, "sat": 1, "on": 1, "mat": 1}
    assert word_frequency("") == {}
    assert word_frequency("Hello, hello!") == {"hello": 2}
    main()
