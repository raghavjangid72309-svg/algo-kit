import pytest

from algo_kit.bitops.single_number import single_number


def test_single_number() -> None:
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([2]) == 2


def test_single_number_empty() -> None:
    with pytest.raises(ValueError):
        single_number([])
