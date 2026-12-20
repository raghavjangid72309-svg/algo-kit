from algo_kit.heap_pq.median_stream import running_medians
def test_running_medians() -> None:
    assert running_medians([2, 3, 4]) == [2.0, 2.5, 3.0]
