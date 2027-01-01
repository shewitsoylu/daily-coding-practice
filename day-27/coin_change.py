"""Day 27: coin change (fewest coins to make an amount)."""


def coin_change(coins: list[int], amount: int) -> int:
    """Return the fewest coins needed to make amount, or -1 if impossible."""
    unreachable = amount + 1
    fewest = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                fewest[total] = min(fewest[total], fewest[total - coin] + 1)
    return fewest[amount] if fewest[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2
    print("All coin-change checks passed.")
