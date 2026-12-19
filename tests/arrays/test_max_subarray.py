import pytest

from algo_kit.arrays.max_subarray import max_subarray_sum


def test_max_subarray_sum() -> None:
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_sum([-5, -2, -9]) == -2


def test_max_subarray_sum_empty() -> None:
    with pytest.raises(ValueError):
        max_subarray_sum([])
