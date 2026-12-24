from algo_kit.dp_extra.dp_14 import min_cost_climbing_stairs


def test_dp_14() -> None:
    assert min_cost_climbing_stairs([10, 15, 20]) == 15
    assert min_cost_climbing_stairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6
