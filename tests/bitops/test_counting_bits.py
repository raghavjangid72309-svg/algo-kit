import pytest

from algo_kit.bitops.counting_bits import count_bits


def test_count_bits() -> None:
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    assert count_bits(0) == [0]


def test_count_bits_negative() -> None:
    with pytest.raises(ValueError):
        count_bits(-1)
