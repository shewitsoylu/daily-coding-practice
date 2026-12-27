# Day 23: Product of Array Except Self

For each position, compute the product of every other element, without
using division.

## Approach

Two passes: first store the product of everything to the left of each index,
then multiply in the product of everything to the right. O(n) time and O(1)
extra space beyond the output.

## Run

```bash
python3 day-23/product_except_self.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
