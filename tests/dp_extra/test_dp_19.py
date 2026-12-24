from algo_kit.dp_extra.dp_19 import max_burst_coins


def test_dp_19() -> None:
    assert max_burst_coins([3, 1, 5, 8]) == 167
