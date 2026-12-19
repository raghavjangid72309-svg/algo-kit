import pytest

from algo_kit.recursion.factorial import factorial


def test_factorial() -> None:
    assert factorial(0) == 1
    assert factorial(5) == 120


def test_factorial_negative() -> None:
    with pytest.raises(ValueError):
        factorial(-1)
