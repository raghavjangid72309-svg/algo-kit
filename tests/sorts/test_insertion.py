from algo_kit.sorts.insertion import insertion_sort


def test_insertion_sort_cases() -> None:
    assert insertion_sort([]) == []
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert insertion_sort(["b", "a", "c"]) == ["a", "b", "c"]
