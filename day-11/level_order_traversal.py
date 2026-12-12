"""Day 11: binary tree level-order traversal using a queue."""

from collections import deque
from dataclasses import dataclass


@dataclass
class TreeNode:
    value: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Return node values grouped by depth, top to bottom."""
    if root is None:
        return []

    levels: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level)
    return levels


if __name__ == "__main__":
    tree = TreeNode(
        1,
        TreeNode(2, TreeNode(4), TreeNode(5)),
        TreeNode(3, None, TreeNode(6)),
    )
    assert level_order(tree) == [[1], [2, 3], [4, 5, 6]]
    assert level_order(TreeNode(7)) == [[7]]
    assert level_order(None) == []
    print("All level-order traversal checks passed.")
