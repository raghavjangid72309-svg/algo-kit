from algo_kit.graphs_extra.gr_16 import bellman_ford


def test_gr_16() -> None:
    assert bellman_ford(4, [(0, 1, 4), (0, 2, 5), (1, 2, -2), (2, 3, 3)], 0) == [0, 4, 2, 5]
    assert bellman_ford(2, [(0, 1, -1), (1, 0, -1)], 0) is None
