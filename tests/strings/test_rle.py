from algo_kit.strings.rle import encode_rle


def test_encode_rle() -> None:
    assert encode_rle("aaabbc") == "3a2b1c"
    assert encode_rle("") == ""
