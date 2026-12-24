# Day 20: Container With Most Water

Given heights of vertical lines, find two lines that together with the
x-axis form a container holding the most water.

## Approach

Start with pointers at both ends (widest container) and repeatedly move the
shorter side inward: keeping the shorter line can never increase the area
because the width only shrinks. O(n) time, O(1) extra space.

## Run

```bash
python3 day-20/container_with_most_water.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
