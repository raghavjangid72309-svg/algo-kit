from algo_kit.dp_extra.dp_17 import longest_palindromic_subseq_len


def test_dp_17() -> None:
    assert longest_palindromic_subseq_len("bbbab") == 4
    assert longest_palindromic_subseq_len("cbbd") == 2
