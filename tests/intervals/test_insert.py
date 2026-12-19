from algo_kit.intervals.insert import insert_interval


def test_insert_interval() -> None:
    assert insert_interval([(1, 3), (6, 9)], (2, 5)) == [(1, 5), (6, 9)]
    assert insert_interval([], (5, 7)) == [(5, 7)]
