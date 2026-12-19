from algo_kit.strings.reverse_words import reverse_words


def test_reverse_words() -> None:
    assert reverse_words("  hello   world  ") == "world hello"
    assert reverse_words("   ") == ""
