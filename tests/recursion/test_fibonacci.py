import pytest

from algo_kit.recursion.fibonacci import fibonacci


def test_fibonacci() -> None:
    assert fibonacci(0) == 0
    assert fibonacci(7) == 13


def test_fibonacci_negative() -> None:
    with pytest.raises(ValueError):
        fibonacci(-2)
