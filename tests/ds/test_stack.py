import pytest

from algo_kit.ds.stack import Stack


def test_stack_lifo() -> None:
    s: Stack[int] = Stack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert len(s) == 1


def test_stack_empty_errors() -> None:
    s: Stack[int] = Stack()
    with pytest.raises(IndexError):
        s.pop()
