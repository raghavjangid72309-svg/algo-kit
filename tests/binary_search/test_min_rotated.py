from algo_kit.binary_search.min_rotated import find_min_rotated

def test_find_min_rotated() -> None:
    assert find_min_rotated([3, 4, 5, 1, 2]) == 1
    assert find_min_rotated([11, 13, 15, 17]) == 11
