from algo_kit.linked_list.node import from_list, to_list


def test_roundtrip() -> None:
    assert to_list(from_list([1, 2, 3])) == [1, 2, 3]
    assert to_list(from_list([])) == []
