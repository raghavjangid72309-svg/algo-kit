from algo_kit.heap_pq.top_k_freq import top_k_frequent
def test_top_k_frequent() -> None:
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
