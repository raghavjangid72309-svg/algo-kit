from algo_kit.matrix.rotate_90 import rotate_clockwise


def test_rotate_clockwise() -> None:
    assert rotate_clockwise([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
