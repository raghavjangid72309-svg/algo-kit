from algo_kit.intervals_extra.summary_ranges import summary_ranges
def test_summary_ranges() -> None:
    assert summary_ranges([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"]
