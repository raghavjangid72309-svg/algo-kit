import pytest

from algo_kit.math.mod_pow import mod_pow


def test_mod_pow() -> None:
    assert mod_pow(2, 10, 1000) == 24
    assert mod_pow(3, 0, 7) == 1


def test_mod_pow_invalid() -> None:
    with pytest.raises(ValueError):
        mod_pow(2, 3, 0)
