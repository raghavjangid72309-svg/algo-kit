from algo_kit.prefix_sum.build_prefix import build_prefix_sums

def test_build_prefix_sums() -> None:
    assert build_prefix_sums([1, 2, 3]) == [0, 1, 3, 6]
    assert build_prefix_sums([]) == [0]
