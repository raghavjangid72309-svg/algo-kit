import pytest

from algo_kit.sorts.counting import counting_sort


def test_counting_sort_cases() -> None:
    assert counting_sort([]) == []
    assert counting_sort([4, 2, 2, 8, 3, 3, 1]) == [1, 2, 2, 3, 3, 4, 8]


def test_counting_sort_rejects_negative() -> None:
    with pytest.raises(ValueError):
        counting_sort([1, -1])
