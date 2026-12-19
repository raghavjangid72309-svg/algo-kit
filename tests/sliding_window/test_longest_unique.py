from algo_kit.sliding_window.longest_unique import length_of_longest_substring


def test_length_of_longest_substring() -> None:
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("") == 0
