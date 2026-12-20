from algo_kit.intervals_extra.iv_07 import solve


def test_iv_07() -> None:
    assert solve([(3, 4), (1, 2)]) == [(1, 2), (3, 4)]
