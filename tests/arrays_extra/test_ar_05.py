from algo_kit.arrays_extra.ar_05 import majority_element


def test_ar_05() -> None:
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    assert majority_element([1, 2, 3, 4]) is None
