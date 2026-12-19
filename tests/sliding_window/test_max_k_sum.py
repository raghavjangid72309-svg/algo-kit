import pytest

from algo_kit.sliding_window.max_k_sum import max_window_sum


def test_max_window_sum() -> None:
    assert max_window_sum([2, 1, 5, 1, 3, 2], 3) == 9


def test_max_window_sum_invalid() -> None:
    with pytest.raises(ValueError):
        max_window_sum([1, 2], 3)
