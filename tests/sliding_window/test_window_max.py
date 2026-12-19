from algo_kit.sliding_window.window_max import sliding_window_max


def test_sliding_window_max() -> None:
    assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
