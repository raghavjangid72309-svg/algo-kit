from algo_kit.sorts.heap import heap_sort


def test_heap_sort_cases() -> None:
    assert heap_sort([]) == []
    assert heap_sort([7, -2, 5, 0, 5]) == [-2, 0, 5, 5, 7]
