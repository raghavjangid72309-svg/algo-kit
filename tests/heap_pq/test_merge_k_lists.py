from algo_kit.heap_pq.merge_k_lists import merge_k_sorted
def test_merge_k_sorted() -> None:
    assert merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]
