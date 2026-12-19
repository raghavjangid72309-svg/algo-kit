from algo_kit.trees.traversal import TreeNode, inorder


def test_inorder() -> None:
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    assert inorder(root) == [1, 2, 3]
    assert inorder(None) == []
