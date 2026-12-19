from algo_kit.arrays.two_sum import two_sum


def test_two_sum_basic() -> None:
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)


def test_two_sum_negatives_and_missing() -> None:
    assert two_sum([-3, 4, 3, 90], 0) == (0, 2)
    assert two_sum([1, 2, 3], 10) is None
