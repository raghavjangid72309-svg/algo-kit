from algo_kit.intervals_extra.max_overlap_point import max_overlap_count
def test_max_overlap_count() -> None:
    assert max_overlap_count([(1, 5), (2, 6), (4, 8)]) == 3
