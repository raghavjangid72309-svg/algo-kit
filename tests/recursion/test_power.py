import pytest

from algo_kit.recursion.power import fast_power


def test_fast_power() -> None:
    assert fast_power(2.0, 10) == pytest.approx(1024.0)
    assert fast_power(2.0, -2) == pytest.approx(0.25)
    assert fast_power(5.0, 0) == pytest.approx(1.0)
