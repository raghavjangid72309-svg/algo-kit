from algo_kit.matrix.set_zeroes import set_zeroes


def test_set_zeroes() -> None:
    assert set_zeroes([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
