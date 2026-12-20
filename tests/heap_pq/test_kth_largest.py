from algo_kit.heap_pq.kth_largest import find_kth_largest
def test_find_kth_largest() -> None:
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
