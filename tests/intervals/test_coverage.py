from algo_kit.intervals.coverage import covered_length


def test_covered_length() -> None:
    assert covered_length([(1, 4), (3, 6), (8, 10)]) == 7
    assert covered_length([]) == 0
