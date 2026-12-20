from algo_kit.intervals_extra.iv_10 import solve


def test_iv_10() -> None:
    assert solve([(1, 4), (2, 7)]) == [3, 5]
