from algo_kit.binary_search.rotated_search import search_rotated

def test_search_rotated() -> None:
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
