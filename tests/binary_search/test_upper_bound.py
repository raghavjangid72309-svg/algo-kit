from algo_kit.binary_search.upper_bound import upper_bound

def test_upper_bound() -> None:
    assert upper_bound([1, 2, 2, 4], 2) == 3
    assert upper_bound([1, 2, 4], 0) == 0
