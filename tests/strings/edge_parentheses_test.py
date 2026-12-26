from algo_kit.strings.valid_parentheses import is_valid_parentheses
def test_edge(): assert is_valid_parentheses('([{}])') is True and is_valid_parentheses('(]') is False
