from algo_kit.sorts.quick import quick_sort


def test_quick_sort_cases() -> None:
    assert quick_sort([]) == []
    assert quick_sort([3, 6, 8, 10, 1, 2, 1]) == [1, 1, 2, 3, 6, 8, 10]
