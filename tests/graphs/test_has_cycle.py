from algo_kit.graphs.has_cycle import has_cycle_directed


def test_has_cycle_directed() -> None:
    assert has_cycle_directed(3, [(0, 1), (1, 2), (2, 0)]) is True
    assert has_cycle_directed(3, [(0, 1), (1, 2)]) is False
