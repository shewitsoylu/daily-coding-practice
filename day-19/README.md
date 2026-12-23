# Day 19: Move Zeroes

Move all zeroes to the end of a list while keeping the relative order of the
non-zero elements.

## Approach

Collect the non-zero values in order, then pad with as many zeroes as were
removed. O(n) time and O(n) space for the returned list.

## Run

```bash
python3 day-19/move_zeroes.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
