from algo_kit.dp_extra.dp_12 import can_partition_equal_subset


def test_dp_12() -> None:
    assert can_partition_equal_subset([1, 5, 11, 5]) is True
    assert can_partition_equal_subset([1, 2, 3, 5]) is False
