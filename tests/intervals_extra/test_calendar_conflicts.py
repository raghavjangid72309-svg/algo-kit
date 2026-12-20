from algo_kit.intervals_extra.calendar_conflicts import conflict_indices
def test_conflict_indices() -> None:
    assert conflict_indices([(10, 20), (15, 25), (25, 30)]) == [1]
