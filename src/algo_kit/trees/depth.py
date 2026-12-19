"""Maximum depth of a binary tree."""

from __future__ import annotations

from algo_kit.trees.traversal import TreeNode


def max_depth(root: TreeNode | None) -> int:
    """Return the number of nodes along the longest root-to-leaf path."""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
