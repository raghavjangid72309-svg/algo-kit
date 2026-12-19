from algo_kit.sliding_window.permutation_in_string import check_inclusion


def test_check_inclusion() -> None:
    assert check_inclusion("ab", "eidbaooo") is True
    assert check_inclusion("ab", "eidboaoo") is False
