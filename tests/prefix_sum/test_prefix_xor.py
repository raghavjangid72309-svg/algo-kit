from algo_kit.prefix_sum.prefix_xor import xor_queries

def test_xor_queries() -> None:
    assert xor_queries([1, 3, 4, 8], [(0, 1), (1, 2), (0, 3)]) == [2, 7, 14]
