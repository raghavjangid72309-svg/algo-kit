from algo_kit.prefix_sum.pivot_index import pivot_index

def test_pivot_index() -> None:
    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3
    assert pivot_index([1, 2, 3]) == -1
