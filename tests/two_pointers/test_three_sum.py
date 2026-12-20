from algo_kit.two_pointers.three_sum import three_sum


def test_three_sum_standard() -> None:
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]


def test_three_sum_duplicates_and_edge_cases() -> None:
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([]) == []
    assert three_sum([0, 1]) == []
    assert three_sum([1, 2, 3]) == []
