"""Day 25: number of islands in a grid."""


def number_of_islands(grid: list[list[str]]) -> int:
    """Count connected groups of '1' cells (4-directionally)."""
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen: set[tuple[int, int]] = set()
    islands = 0

    def flood(row: int, col: int) -> None:
        stack = [(row, col)]
        seen.add((row, col))
        while stack:
            r, c = stack.pop()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] == "1"
                    and (nr, nc) not in seen
                ):
                    seen.add((nr, nc))
                    stack.append((nr, nc))

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "1" and (row, col) not in seen:
                islands += 1
                flood(row, col)
    return islands


if __name__ == "__main__":
    assert number_of_islands([["1", "1", "0"], ["1", "0", "0"], ["0", "0", "1"]]) == 2
    assert number_of_islands([["0", "0"], ["0", "0"]]) == 0
    assert number_of_islands([["1"]]) == 1
    assert number_of_islands([]) == 0
    print("All number-of-islands checks passed.")
