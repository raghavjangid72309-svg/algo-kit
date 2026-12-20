from algo_kit.intervals_extra.iv_08 import solve


def test_iv_08() -> None:
    assert solve([(1, 5), (4, 8)], 5) == 2
