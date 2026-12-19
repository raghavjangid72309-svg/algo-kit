from algo_kit.sorts.selection import selection_sort


def test_selection_sort_cases() -> None:
    assert selection_sort([]) == []
    assert selection_sort([9, -1, 4, 0, 4]) == [-1, 0, 4, 4, 9]
