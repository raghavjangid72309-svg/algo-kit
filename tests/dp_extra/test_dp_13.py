from algo_kit.dp_extra.dp_13 import count_target_sum_ways


def test_dp_13() -> None:
    assert count_target_sum_ways([1, 1, 1, 1, 1], 3) == 5
    assert count_target_sum_ways([1], 2) == 0
