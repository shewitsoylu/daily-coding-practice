# Day 16: Maximum Subarray

Find the largest sum of any contiguous non-empty subarray.

## Approach

Kadane's algorithm scans the list once, keeping the best sum of a subarray
ending at the current position. At each value, either extend the previous
subarray or start a new one at that value, whichever is larger, and track the
overall best. This takes O(n) time and O(1) extra space.

## Run

```bash
python3 day-16/maximum_subarray.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
