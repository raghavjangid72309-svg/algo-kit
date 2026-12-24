from algo_kit.sorts_extra.so_03 import bucket_sort_unit


def test_so_03() -> None:
    assert bucket_sort_unit([0.897, 0.565, 0.656, 0.1234, 0.665, 0.3434]) == [
        0.1234,
        0.3434,
        0.565,
        0.656,
        0.665,
        0.897,
    ]
