from algo_kit.search.linear import linear_search


def test_linear_search_cases() -> None:
    assert linear_search([], 1) == -1
    assert linear_search([10, 20, 30, 20], 20) == 1
    assert linear_search([10, 20, 30], 99) == -1
