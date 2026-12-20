from algo_kit.prefix_sum.prefix_min import prefix_mins
def test_prefix_mins() -> None:
    assert prefix_mins([5, 2, 8, 1, 3]) == [5, 2, 2, 1, 1]
