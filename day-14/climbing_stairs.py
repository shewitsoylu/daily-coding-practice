"""Day 14: climbing stairs with dynamic programming."""


def climb_stairs(n: int) -> int:
    """Return the number of ways to climb *n* stairs taking 1 or 2 at a time."""
    if n < 0:
        raise ValueError("n must be non-negative")
    previous, current = 1, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


if __name__ == "__main__":
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    print("All climbing-stairs checks passed.")
