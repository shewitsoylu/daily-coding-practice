# Day 11: Level-Order Traversal

Traverse a binary tree level by level (breadth-first) and group the node
values by depth.

## Approach

Use a queue seeded with the root. Repeatedly take the current queue size as
the width of one level, pop that many nodes, record their values, and enqueue
their children for the next level. This visits every node once, so it takes
O(n) time and O(n) extra space in the worst case.

## Run

```bash
python3 day-11/level_order_traversal.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
