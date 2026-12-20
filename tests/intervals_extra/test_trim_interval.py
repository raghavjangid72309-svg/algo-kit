from algo_kit.intervals_extra.trim_interval import clamp_interval
def test_clamp_interval() -> None:
    assert clamp_interval((1, 10), (3, 7)) == (3, 7)
    assert clamp_interval((1, 2), (5, 8)) is None
