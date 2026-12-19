from algo_kit.recursion.subsets import subsets


def test_subsets() -> None:
    got = subsets([1, 2])
    assert len(got) == 4
    assert sorted(sorted(s) for s in got) == [[], [1], [1, 2], [2]]
