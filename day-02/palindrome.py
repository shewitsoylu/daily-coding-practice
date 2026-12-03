"""Day 2: Palindrome check (回文判断).

A palindrome reads the same forwards and backwards.
This module checks strings while ignoring case, spaces and
punctuation, so "A man, a plan, a canal: Panama" counts.
"""


def is_palindrome(text: str) -> bool:
    """Return True if `text` is a palindrome, ignoring non-alphanumerics."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def is_palindrome_two_pointer(text: str) -> bool:
    """Same check with two pointers, no extra string built."""
    left, right = 0, len(text) - 1
    while left < right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1
        if text[left].lower() != text[right].lower():
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    # Self-tests
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("No 'x' in Nixon")
    assert is_palindrome("")
    assert is_palindrome("a")
    assert not is_palindrome("hello")
    assert not is_palindrome("palindrome")
    assert is_palindrome_two_pointer("racecar")
    assert is_palindrome_two_pointer("A man, a plan, a canal: Panama")
    assert not is_palindrome_two_pointer("hello")
    print("All palindrome tests passed!")

    for sample in ["racecar", "A man, a plan, a canal: Panama", "hello"]:
        print(f"{sample!r} -> {is_palindrome(sample)}")
