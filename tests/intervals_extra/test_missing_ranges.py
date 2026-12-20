from algo_kit.intervals_extra.missing_ranges import find_missing_ranges
def test_find_missing_ranges() -> None:
    assert find_missing_ranges([0, 1, 3, 50, 75], 0, 99) == [[2, 2], [4, 49], [51, 74], [76, 99]]
