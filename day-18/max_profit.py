"""Day 18: best time to buy and sell stock (single transaction)."""


def max_profit(prices: list[int]) -> int:
    """Return the maximum profit from one buy followed by one later sell."""
    lowest = None
    best = 0
    for price in prices:
        if lowest is None or price < lowest:
            lowest = price
        else:
            best = max(best, price - lowest)
    return best


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([1, 2]) == 1
    assert max_profit([]) == 0
    print("All max-profit checks passed.")
