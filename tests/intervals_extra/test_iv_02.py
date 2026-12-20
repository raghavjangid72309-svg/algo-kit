from algo_kit.intervals_extra.iv_02 import solve


def test_iv_02() -> None:
    assert solve((1, 5), (3, 7)) == 2
