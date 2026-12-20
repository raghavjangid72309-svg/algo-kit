from algo_kit.intervals_extra.employee_free_time import common_free_gaps
def test_common_free_gaps() -> None:
    assert common_free_gaps([(1, 3), (2, 4), (6, 8)]) == [(4, 6)]
