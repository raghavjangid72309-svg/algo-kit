from algo_kit.bitops.power_of_two import is_power_of_two


def test_is_power_of_two() -> None:
    assert is_power_of_two(1) is True
    assert is_power_of_two(16) is True
    assert is_power_of_two(18) is False
    assert is_power_of_two(0) is False
