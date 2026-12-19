from algo_kit.graphs.bfs import bfs


def test_bfs() -> None:
    g = {0: [1, 2], 1: [2], 2: [3], 3: []}
    assert bfs(g, 0) == [0, 1, 2, 3]
