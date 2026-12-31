"""Day 26: daily temperatures (days until a warmer day)."""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """For each day, days to wait for a warmer temperature (0 if none)."""
    answer = [0] * len(temperatures)
    stack: list[int] = []  # indices with decreasing temperatures
    for index, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            previous = stack.pop()
            answer[previous] = index - previous
        stack.append(index)
    return answer


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    assert daily_temperatures([]) == []
    print("All daily-temperatures checks passed.")
