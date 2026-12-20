from algo_kit.intervals_extra.split_intervals import count_non_overlapping
def test_count_non_overlapping() -> None:
    assert count_non_overlapping([(1, 2), (2, 3), (3, 4), (1, 3)]) == 3
