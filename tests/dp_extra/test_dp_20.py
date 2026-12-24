from algo_kit.dp_extra.dp_20 import count_decode_ways


def test_dp_20() -> None:
    assert count_decode_ways("226") == 3
    assert count_decode_ways("06") == 0
