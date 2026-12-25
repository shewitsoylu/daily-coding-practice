# Day 21: Group Anagrams

Group a list of words so that anagrams of each other end up in the same
group.

## Approach

Anagrams share the same sorted letters, so use the sorted word as a
dictionary key and append each word to that key's list.

## Run

```bash
python3 day-21/group_anagrams.py
```

The script runs a few `assert` self-tests and prints a confirmation message.
