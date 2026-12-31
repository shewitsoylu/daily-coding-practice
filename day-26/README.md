# Day 26: Daily Temperatures

For each day, find how many days to wait until a warmer temperature;
`0` if no warmer day follows.

## Approach

Monotonic decreasing stack of indices. When a warmer day arrives, pop all
cooler pending days and record the distance. Each index is pushed and popped
at most once, so O(n) time.

## Run

```bash
python3 day-26/daily_temperatures.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
