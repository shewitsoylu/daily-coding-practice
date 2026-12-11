"""Day 10: valid parentheses check using a stack."""


def is_valid(text: str) -> bool:
    """Return True when every bracket in *text* is matched in order."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_valid("")
    assert is_valid("()[]{}")
    assert is_valid("({[]})")
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("(((")
    print("All valid-parentheses checks passed.")
