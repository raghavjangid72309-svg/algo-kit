from algo_kit.search.interpolation import interpolation_search


def test_interpolation_search_cases() -> None:
    assert interpolation_search([], 10) == -1
    assert interpolation_search([10, 20, 30, 40, 50], 40) == 3
    assert interpolation_search([10, 20, 30, 40, 50], 25) == -1
