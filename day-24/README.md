# Day 24: Top K Frequent Elements

Return the `k` values that appear most often in a list, most frequent first.

## Approach

Count occurrences with `collections.Counter`, then sort distinct values by
descending count (ties broken by value for determinism) and take the first
`k`. O(n + m log m) time for `m` distinct values.

## Run

```bash
python3 day-24/top_k_frequent.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
