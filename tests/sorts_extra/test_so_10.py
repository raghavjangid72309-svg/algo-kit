from algo_kit.sorts_extra.so_10 import merge_sort_by


def test_so_10() -> None:
    assert merge_sort_by(["bb", "a", "ccc"], key=len) == ["a", "bb", "ccc"]
