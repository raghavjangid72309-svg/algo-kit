import pytest

from algo_kit.dp.coin_change import min_coins


def test_min_coins() -> None:
    assert min_coins([1, 2, 5], 11) == 3
    assert min_coins([2], 3) == -1
    assert min_coins([1, 5], 0) == 0


def test_min_coins_negative_amount() -> None:
    with pytest.raises(ValueError):
        min_coins([1, 2], -1)
