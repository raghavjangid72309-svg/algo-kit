from algo_kit.two_pointers.valid_palindrome import is_valid_palindrome


def test_valid_palindrome_phrase() -> None:
    assert is_valid_palindrome("A man, a plan, a canal: Panama") is True


def test_valid_palindrome_false_and_edge_cases() -> None:
    assert is_valid_palindrome("race a car") is False
    assert is_valid_palindrome("") is True
    assert is_valid_palindrome("   .,!  ") is True
