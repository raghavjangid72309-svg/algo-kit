from algo_kit.sorts.merge import merge_sort


def test_merge_sort_cases() -> None:
    assert merge_sort([]) == []
    assert merge_sort([10, 3, 7, 1, 9, 2]) == [1, 2, 3, 7, 9, 10]
