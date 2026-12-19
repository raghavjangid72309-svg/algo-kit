from algo_kit.dp.lis import lis_length


def test_lis_length() -> None:
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert lis_length([]) == 0
