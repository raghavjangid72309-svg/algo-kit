import pytest

from algo_kit.ds.queue import Queue


def test_queue_fifo() -> None:
    q: Queue[str] = Queue()
    q.enqueue("a")
    q.enqueue("b")
    assert q.dequeue() == "a"
    assert len(q) == 1


def test_queue_empty_errors() -> None:
    q: Queue[int] = Queue()
    with pytest.raises(IndexError):
        q.dequeue()
