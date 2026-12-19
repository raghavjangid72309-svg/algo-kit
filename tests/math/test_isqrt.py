import pytest

from algo_kit.math.isqrt import isqrt


def test_isqrt() -> None:
    assert isqrt(0) == 0
    assert isqrt(8) == 2
    assert isqrt(16) == 4


def test_isqrt_negative() -> None:
    with pytest.raises(ValueError):
        isqrt(-1)
