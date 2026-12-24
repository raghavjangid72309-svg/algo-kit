from algo_kit.dp_extra.dp_16 import count_palindromic_substrings


def test_dp_16() -> None:
    assert count_palindromic_substrings("abc") == 3
    assert count_palindromic_substrings("aaa") == 6
