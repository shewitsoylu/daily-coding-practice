# Day 18: Best Time to Buy and Sell Stock

Given daily prices, find the maximum profit from buying once and selling
later (or making no transaction at all).

## Approach

Scan once, tracking the lowest price seen so far. At each price, the best
profit achievable by selling today is the price minus that lowest earlier
price; keep the maximum over all days. O(n) time, O(1) extra space.

## Run

```bash
python3 day-18/max_profit.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
