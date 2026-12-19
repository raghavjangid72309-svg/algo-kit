from algo_kit.bitops.missing_number import missing_number


def test_missing_number() -> None:
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2
    assert missing_number([]) == 0
