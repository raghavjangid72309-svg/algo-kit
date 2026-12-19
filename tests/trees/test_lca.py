from algo_kit.trees.lca import lca_bst
from algo_kit.trees.traversal import TreeNode


def test_lca_bst() -> None:
    root = TreeNode(6, TreeNode(2, TreeNode(0), TreeNode(4)), TreeNode(8))
    assert lca_bst(root, 2, 8) == 6
    assert lca_bst(root, 2, 4) == 2
