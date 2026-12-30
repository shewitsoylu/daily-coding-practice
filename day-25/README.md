# Day 25: Number of Islands

Count the connected groups of land cells (`"1"`) in a grid, where land
connects 4-directionally (up, down, left, right).

## Approach

Scan every cell; when an unvisited land cell is found, count one island and
flood-fill its whole connected component with an explicit stack, marking
cells as seen so each is processed once. O(rows x cols) time.

## Run

```bash
python3 day-25/number_of_islands.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
