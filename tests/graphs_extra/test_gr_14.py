from algo_kit.graphs_extra.gr_14 import find_articulation_points


def test_gr_14() -> None:
    assert find_articulation_points(4, [(0, 1), (1, 2), (2, 0), (1, 3)]) == [1]
