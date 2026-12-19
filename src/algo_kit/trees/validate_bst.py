"""Binary search tree validation."""

from __future__ import annotations

from algo_kit.trees.traversal import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    """Return True if root satisfies strict BST ordering invariants."""

    def check(node: TreeNode | None, low: int | None, high: int | None) -> bool:
        if node is None:
            return True
        if low is not None and node.val <= low:
            return False
        if high is not None and node.val >= high:
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, None, None)
