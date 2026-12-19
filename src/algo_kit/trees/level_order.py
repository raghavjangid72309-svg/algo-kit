"""Level-order breadth-first traversal."""

from __future__ import annotations

from collections import deque

from algo_kit.trees.traversal import TreeNode


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Return values grouped level by level from top to bottom."""
    if root is None:
        return []
    levels: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        size = len(queue)
        level: list[int] = []
        for _ in range(size):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level)
    return levels
