import pytest

from algo_kit.bitops.popcount import hamming_weight


def test_hamming_weight() -> None:
    assert hamming_weight(0) == 0
    assert hamming_weight(11) == 3  # 1011


def test_hamming_weight_negative() -> None:
    with pytest.raises(ValueError):
        hamming_weight(-1)
