# Day 22: Longest Substring Without Repeating Characters

Find the length of the longest substring whose characters are all distinct.

## Approach

Sliding window: keep the last index of each character and a window start.
When a character repeats inside the current window, jump the start past its
previous occurrence. Track the widest window seen. O(n) time.

## Run

```bash
python3 day-22/longest_unique_substring.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
