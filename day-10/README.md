# Day 10: Valid Parentheses

Check whether the brackets `()`, `[]`, and `{}` in a string are matched in
the correct order.

## Approach

Scan the string once with a stack. Push each opening bracket onto the stack.
For a closing bracket, pop the stack and check that it holds the matching
opening bracket. The string is valid only if every closing bracket matches
and the stack is empty at the end. This takes O(n) time and O(n) extra space
in the worst case.

## Run

```bash
python3 day-10/valid_parentheses.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
