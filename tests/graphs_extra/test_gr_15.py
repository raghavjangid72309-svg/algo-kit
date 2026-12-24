from algo_kit.graphs_extra.gr_15 import kosaraju_scc


def test_gr_15() -> None:
    sccs = kosaraju_scc(5, [(0, 1), (1, 2), (2, 0), (1, 3), (3, 4)])
    assert sccs == [[0, 1, 2], [3], [4]]
