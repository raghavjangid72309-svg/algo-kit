from algo_kit.intervals_extra.span_length import total_covered_length
def test_total_covered_length() -> None:
    assert total_covered_length([(1, 4), (3, 6), (8, 10)]) == 7
