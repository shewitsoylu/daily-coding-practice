"""Day 17: Min stack.

A stack that also reports its minimum element in O(1) time.

Idea: keep a second stack whose top is always the minimum of the
main stack. When pushing a value, push min(value, current minimum)
onto the helper stack; when popping, pop both stacks together.
"""


class MinStack:
    def __init__(self) -> None:
        self._values: list[int] = []
        self._mins: list[int] = []

    def push(self, value: int) -> None:
        self._values.append(value)
        current_min = self._mins[-1] if self._mins else value
        self._mins.append(min(value, current_min))

    def pop(self) -> int:
        if not self._values:
            raise IndexError("pop from empty MinStack")
        self._mins.pop()
        return self._values.pop()

    def top(self) -> int:
        if not self._values:
            raise IndexError("top of empty MinStack")
        return self._values[-1]

    def get_min(self) -> int:
        if not self._mins:
            raise IndexError("get_min of empty MinStack")
        return self._mins[-1]

    def __len__(self) -> int:
        return len(self._values)


def _self_test() -> None:
    stack = MinStack()
    for value in (-2, 0, -3):
        stack.push(value)
    assert stack.get_min() == -3
    assert stack.pop() == -3
    assert stack.top() == 0
    assert stack.get_min() == -2
    assert len(stack) == 2

    # Duplicate minima: popping one copy must keep the other.
    stack.push(-2)
    assert stack.get_min() == -2
    stack.pop()
    assert stack.get_min() == -2

    single = MinStack()
    single.push(42)
    assert single.top() == 42
    assert single.get_min() == 42


if __name__ == "__main__":
    _self_test()
    print("All min stack tests passed.")
