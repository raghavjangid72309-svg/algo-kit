from algo_kit.heap_pq.kth_smallest_matrix import kth_smallest_matrix
def test_kth_smallest_matrix() -> None:
    assert kth_smallest_matrix([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8) == 13
