# Day 15: Longest Common Prefix

Find the longest prefix shared by every string in a list.

## Approach

Start with the first word as the candidate prefix. For each remaining word,
shorten the candidate from the end until the word starts with it. An empty
candidate means there is no common prefix.

## Run

```bash
python3 day-15/longest_common_prefix.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
