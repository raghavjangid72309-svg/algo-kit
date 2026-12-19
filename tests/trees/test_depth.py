from algo_kit.trees.depth import max_depth
from algo_kit.trees.traversal import TreeNode


def test_max_depth() -> None:
    root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
    assert max_depth(root) == 3
    assert max_depth(None) == 0
