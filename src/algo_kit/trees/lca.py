"""Lowest common ancestor in a binary search tree."""

from __future__ import annotations

from algo_kit.trees.traversal import TreeNode


def lca_bst(root: TreeNode | None, p: int, q: int) -> int | None:
    """Return the LCA value of p and q in a BST, or None if missing."""
    cur = root
    low, high = min(p, q), max(p, q)
    while cur is not None:
        if high < cur.val:
            cur = cur.left
        elif low > cur.val:
            cur = cur.right
        else:
            return cur.val
    return None
