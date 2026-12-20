from algo_kit.intervals_extra.iv_01 import solve


def test_iv_01() -> None:
    assert solve((1, 3), (2, 4)) is True
