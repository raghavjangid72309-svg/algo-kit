from algo_kit.heap_pq.k_closest import k_closest_points
def test_k_closest_points() -> None:
    assert k_closest_points([(1, 3), (-2, 2)], 1) == [(-2, 2)]
