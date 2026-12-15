# Day 14: Climbing Stairs

Count the ways to climb `n` stairs when each step moves up 1 or 2 stairs.

## Approach

The number of ways to reach stair `n` is the sum of the ways to reach stairs
`n - 1` and `n - 2`, so only the previous two values need to be kept. This
dynamic-programming scan takes O(n) time and O(1) extra space.

## Run

```bash
python3 day-14/climbing_stairs.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
