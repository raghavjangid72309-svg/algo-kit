from algo_kit.graphs_extra.gr_11 import is_bipartite


def test_gr_11() -> None:
    assert is_bipartite(4, [(0, 1), (1, 2), (2, 3), (3, 0)]) is True
    assert is_bipartite(3, [(0, 1), (1, 2), (2, 0)]) is False
