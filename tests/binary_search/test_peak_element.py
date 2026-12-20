from algo_kit.binary_search.peak_element import find_peak_element

def test_find_peak_element() -> None:
    assert find_peak_element([1, 2, 3, 1]) == 2
