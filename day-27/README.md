# Day 27: Coin Change

Given coin denominations and a target amount, find the fewest coins that
make up the amount, or `-1` if it cannot be made.

## Approach

Bottom-up dynamic programming: `fewest[total]` is the minimum coins for
each subtotal up to the target, built from smaller subtotals plus one coin.
O(amount x len(coins)) time, O(amount) space.

## Run

```bash
python3 day-27/coin_change.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
