from algo_kit.matrix.search_sorted import search_matrix


def test_search_matrix() -> None:
    grid = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    assert search_matrix(grid, 5) is True
    assert search_matrix(grid, 20) is False
