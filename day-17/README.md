# Day 17: Min Stack

Implement a stack that supports `push`, `pop`, `top`, and retrieving
the minimum element, all in O(1) time.

## Approach

Keep two parallel stacks:

- `_values` stores the pushed values as usual.
- `_mins` stores, at each depth, the minimum of all values up to
  that depth. Pushing `value` appends `min(value, previous minimum)`
  to `_mins`; popping removes the top of both stacks.

Because `_mins[-1]` always equals the minimum of the whole stack,
`get_min()` is a single lookup. The extra space is O(n).

## Run

```bash
python3 day-17/min_stack.py
```

The script runs a few `assert` self-tests (including duplicate
minima) and prints a confirmation message when they pass.
