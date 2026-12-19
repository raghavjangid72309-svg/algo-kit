from algo_kit.search.jump import jump_search


def test_jump_search_cases() -> None:
    assert jump_search([], 10) == -1
    assert jump_search([0, 1, 1, 2, 3, 5, 8, 13, 21], 8) == 6
    assert jump_search([0, 1, 1, 2, 3, 5, 8, 13, 21], 99) == -1
