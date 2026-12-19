from algo_kit.sorts.bubble import bubble_sort


def test_bubble_sort_empty_and_single() -> None:
    assert bubble_sort([]) == []
    assert bubble_sort([42]) == [42]


def test_bubble_sort_order_and_immutability() -> None:
    original = [5, 1, 4, 2, 8, 2]
    assert bubble_sort(original) == [1, 2, 2, 4, 5, 8]
    assert original == [5, 1, 4, 2, 8, 2]
