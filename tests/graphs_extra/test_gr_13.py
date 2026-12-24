from algo_kit.graphs_extra.gr_13 import find_bridges


def test_gr_13() -> None:
    assert find_bridges(4, [(0, 1), (1, 2), (2, 0), (1, 3)]) == [(1, 3)]
