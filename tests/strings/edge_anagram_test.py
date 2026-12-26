from algo_kit.strings.is_anagram import is_anagram
def test_edge(): assert is_anagram('listen', 'silent') is True and is_anagram('a', 'ab') is False
