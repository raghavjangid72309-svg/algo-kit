from algo_kit.strings.palindrome import is_palindrome


def test_is_palindrome() -> None:
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
