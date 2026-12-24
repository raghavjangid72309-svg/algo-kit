from algo_kit.graphs_extra.gr_20 import dag_shortest_paths


def test_gr_20() -> None:
    edges = [(0, 1, 5), (0, 2, 3), (1, 3, 6), (1, 2, 2), (2, 4, 4), (2, 5, 2), (2, 3, 7)]
    assert dag_shortest_paths(6, edges, 1)[4] == 6
