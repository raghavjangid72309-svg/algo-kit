import pytest

from algo_kit.ds.deque import Deque


def test_deque_ends() -> None:
    d: Deque[int] = Deque()
    d.append_right(2)
    d.append_left(1)
    assert d.pop_left() == 1
    assert d.pop_right() == 2


def test_deque_empty_errors() -> None:
    d: Deque[int] = Deque()
    with pytest.raises(IndexError):
        d.pop_left()
