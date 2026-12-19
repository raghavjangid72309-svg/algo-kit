import pytest

from algo_kit.math.factorial_zeros import trailing_zeros


def test_trailing_zeros() -> None:
    assert trailing_zeros(5) == 1
    assert trailing_zeros(25) == 6


def test_trailing_zeros_negative() -> None:
    with pytest.raises(ValueError):
        trailing_zeros(-3)
