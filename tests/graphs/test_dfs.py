from algo_kit.graphs.dfs import dfs


def test_dfs() -> None:
    g = {0: [1, 2], 1: [3], 2: [4], 3: [], 4: []}
    assert dfs(g, 0) == [0, 1, 3, 2, 4]
