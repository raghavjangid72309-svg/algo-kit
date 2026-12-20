from algo_kit.binary_search.lower_bound import lower_bound

def test_lower_bound() -> None:
    assert lower_bound([1, 2, 2, 4], 2) == 1
    assert lower_bound([1, 2, 4], 5) == 3
