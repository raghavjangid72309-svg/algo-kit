from algo_kit.dp_extra.dp_11 import cut_rod_max_revenue


def test_dp_11() -> None:
    assert cut_rod_max_revenue([1, 5, 8, 9, 10, 17, 17, 20], 8) == 22
    assert cut_rod_max_revenue([2, 5, 7, 8], 0) == 0
