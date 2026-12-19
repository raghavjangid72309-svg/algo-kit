from algo_kit.recursion.gcd import gcd


def test_gcd() -> None:
    assert gcd(48, 18) == 6
    assert gcd(-12, 8) == 4
    assert gcd(0, 7) == 7
