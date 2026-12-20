from algo_kit.binary_search.search_insert import search_insert

def test_search_insert() -> None:
    assert search_insert([1, 3, 5, 6], 5) == 2
    assert search_insert([1, 3, 5, 6], 2) == 1
