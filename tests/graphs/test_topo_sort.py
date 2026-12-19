from algo_kit.graphs.topo_sort import topo_sort


def test_topo_sort() -> None:
    order = topo_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)])
    assert len(order) == 4
    assert order.index(0) < order.index(1) < order.index(3)
    assert topo_sort(2, [(0, 1), (1, 0)]) == []
