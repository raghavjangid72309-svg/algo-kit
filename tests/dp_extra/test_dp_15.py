from algo_kit.dp_extra.dp_15 import can_word_break


def test_dp_15() -> None:
    assert can_word_break("leetcode", ["leet", "code"]) is True
    assert can_word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
