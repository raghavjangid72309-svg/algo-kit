import pytest

from algo_kit.dp.knapsack import knapsack_01


def test_knapsack_01() -> None:
    assert knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack_01([], [], 5) == 0


def test_knapsack_01_invalid() -> None:
    with pytest.raises(ValueError):
        knapsack_01([1], [2, 3], 5)
