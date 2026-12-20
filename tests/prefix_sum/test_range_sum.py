import pytest
from algo_kit.prefix_sum.range_sum import range_sum

def test_range_sum() -> None:
    assert range_sum([2, 4, 6, 8], 1, 3) == 18
    with pytest.raises(ValueError):
        range_sum([1, 2], 1, 0)
