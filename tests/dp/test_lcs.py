from algo_kit.dp.lcs import longest_common_subsequence


def test_lcs_cases() -> None:
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "def") == 0
