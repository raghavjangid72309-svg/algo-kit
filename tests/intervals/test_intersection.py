from algo_kit.intervals.intersection import interval_intersection


def test_interval_intersection() -> None:
    first = [(0, 2), (5, 10), (13, 23), (24, 25)]
    second = [(1, 5), (8, 12), (15, 24), (25, 26)]
    assert interval_intersection(first, second) == [(1, 2), (5, 5), (8, 10), (15, 23), (24, 24), (25, 25)]
