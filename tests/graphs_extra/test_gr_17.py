from algo_kit.graphs_extra.gr_17 import floyd_warshall


def test_gr_17() -> None:
    mat = floyd_warshall(3, [(0, 1, 4), (1, 2, 5), (0, 2, 15)])
    assert mat[0][2] == 9
