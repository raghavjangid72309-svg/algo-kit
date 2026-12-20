from algo_kit.prefix_sum.diff_array import apply_range_increments

def test_apply_range_increments() -> None:
    assert apply_range_increments(5, [(1, 3, 2), (2, 4, 3)]) == [0, 2, 5, 5, 3]
