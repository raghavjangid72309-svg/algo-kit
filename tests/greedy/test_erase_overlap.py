from algo_kit.greedy.erase_overlap import erase_overlap_intervals


def test_erase_overlap_intervals() -> None:
    assert erase_overlap_intervals([(1, 2), (2, 3), (3, 4), (1, 3)]) == 1
    assert erase_overlap_intervals([(1, 2), (1, 2), (1, 2)]) == 2
