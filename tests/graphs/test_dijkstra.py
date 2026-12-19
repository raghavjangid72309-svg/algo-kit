import pytest

from algo_kit.graphs.dijkstra import dijkstra


def test_dijkstra() -> None:
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    assert dijkstra(4, edges, 0) == [0, 3, 1, 4]


def test_dijkstra_negative_edge() -> None:
    with pytest.raises(ValueError):
        dijkstra(2, [(0, 1, -1)], 0)
