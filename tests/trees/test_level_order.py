from algo_kit.trees.level_order import level_order
from algo_kit.trees.traversal import TreeNode


def test_level_order() -> None:
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert level_order(root) == [[3], [9, 20], [15, 7]]
    assert level_order(None) == []
