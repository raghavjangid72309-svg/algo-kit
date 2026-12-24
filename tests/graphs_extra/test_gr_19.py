from algo_kit.graphs_extra.gr_19 import prim_mst_weight


def test_gr_19() -> None:
    assert prim_mst_weight(4, [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]) == 19
