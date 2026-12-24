from algo_kit.binary_search_extra.bs_18 import painters_partition_time


def test_bs_18() -> None:
    assert painters_partition_time([10, 20, 30, 40], 2) == 60
