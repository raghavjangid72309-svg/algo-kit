import pytest

from algo_kit.ds.min_heap import MinHeap


def test_min_heap_order() -> None:
    h: MinHeap[int] = MinHeap()
    for x in [10, 3, 7, 1]:
        h.push(x)
    assert h.peek() == 1
    assert [h.pop() for _ in range(len(h))] == [1, 3, 7, 10]


def test_min_heap_empty() -> None:
    h: MinHeap[int] = MinHeap()
    with pytest.raises(IndexError):
        h.pop()
