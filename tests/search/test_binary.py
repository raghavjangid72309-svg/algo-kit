from algo_kit.search.binary import binary_search


def test_binary_search_cases() -> None:
    assert binary_search([], 5) == -1
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert binary_search([1, 3, 5, 7, 9], 2) == -1
