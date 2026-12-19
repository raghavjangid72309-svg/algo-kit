from algo_kit.intervals.overlap import can_attend_all


def test_can_attend_all() -> None:
    assert can_attend_all([(0, 30), (5, 10), (15, 20)]) is False
    assert can_attend_all([(7, 10), (2, 4)]) is True
