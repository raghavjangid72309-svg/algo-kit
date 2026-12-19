from algo_kit.arrays.rotate import rotate_right


def test_rotate_right() -> None:
    assert rotate_right([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert rotate_right([1, 2, 3], 3) == [1, 2, 3]
    assert rotate_right([], 4) == []
