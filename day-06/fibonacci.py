"""Day 6: Fibonacci numbers.

Return the first n Fibonacci numbers, starting from 0, 1.
"""


def fibonacci(n: int) -> list[int]:
    result: list[int] = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


def main() -> None:
    print(fibonacci(10))


if __name__ == "__main__":
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(2) == [0, 1]
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    main()
