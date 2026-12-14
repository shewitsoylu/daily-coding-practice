# Day 13: Reverse a Linked List

Reverse a singly linked list in place and return the new head.

## Approach

Walk the list once with three pointers: `previous`, `current`, and the saved
`following` node. Point each node's `next` back at `previous`, then advance.
This takes O(n) time and O(1) extra space.

## Run

```bash
python3 day-13/reverse_linked_list.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
