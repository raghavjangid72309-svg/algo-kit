from algo_kit.intervals_extra.partition_labels import partition_labels
def test_partition_labels() -> None:
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
