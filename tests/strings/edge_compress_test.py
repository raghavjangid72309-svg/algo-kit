from algo_kit.strings.compress_string import compress_string
def test_edge(): assert compress_string('') == '' and compress_string('aabcccccaaa') == 'a2b1c5a3'
