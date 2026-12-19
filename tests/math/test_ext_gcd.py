from algo_kit.math.ext_gcd import extended_gcd


def test_extended_gcd() -> None:
    g, x, y = extended_gcd(30, 12)
    assert g == 6
    assert 30 * x + 12 * y == g
