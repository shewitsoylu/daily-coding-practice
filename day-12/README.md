# Day 12: Merge Intervals

Merge all overlapping intervals in a list of `[start, end]` pairs.

## Approach

Sort the intervals by start time, then sweep through them once. If the next
interval starts before the current merged interval ends, extend the merged
end; otherwise start a new merged interval. Sorting dominates the cost, so
this takes O(n log n) time and O(n) extra space.

## Run

```bash
python3 day-12/merge_intervals.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
