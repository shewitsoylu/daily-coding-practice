"""Day 15: longest common prefix of a list of strings."""


def longest_common_prefix(words: list[str]) -> str:
    """Return the longest prefix shared by every word in *words*."""
    if not words:
        return ""

    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


if __name__ == "__main__":
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["interspecies", "interstellar", "interstate"]) == "inters"
    assert longest_common_prefix(["alone"]) == "alone"
    assert longest_common_prefix([]) == ""
    print("All longest-common-prefix checks passed.")
