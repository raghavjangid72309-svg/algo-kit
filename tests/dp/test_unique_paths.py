import pytest

from algo_kit.dp.unique_paths import unique_paths


def test_unique_paths() -> None:
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3


def test_unique_paths_invalid() -> None:
    with pytest.raises(ValueError):
        unique_paths(0, 3)
