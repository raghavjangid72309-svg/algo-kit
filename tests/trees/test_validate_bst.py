from algo_kit.trees.traversal import TreeNode
from algo_kit.trees.validate_bst import is_valid_bst


def test_is_valid_bst() -> None:
    valid = TreeNode(2, TreeNode(1), TreeNode(3))
    invalid = TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))
    assert is_valid_bst(valid) is True
    assert is_valid_bst(invalid) is False
