# Day 28: Search in Rotated Sorted Array

Given an array that was sorted ascending and then rotated at some pivot,
find the index of a target value, or `-1` if it is absent.

## Approach

Binary search: at each step one half of the remaining range is still sorted,
so check whether the target lies inside that sorted half and discard the
other half. O(log n) time, O(1) space.

## Run

```bash
python3 day-28/search_rotated_array.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
