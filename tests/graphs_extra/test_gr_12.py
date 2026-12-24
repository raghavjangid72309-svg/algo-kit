from algo_kit.graphs_extra.gr_12 import count_connected_components


def test_gr_12() -> None:
    assert count_connected_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
