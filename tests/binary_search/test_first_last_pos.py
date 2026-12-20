from algo_kit.binary_search.first_last_pos import search_range

def test_search_range() -> None:
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
