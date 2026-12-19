"""Breadth-first search traversal."""

from __future__ import annotations

from collections import deque


def bfs(graph: dict[int, list[int]], start: int) -> list[int]:
    """Return nodes reachable from start in BFS order."""
    if start not in graph:
        return [start]
    visited: set[int] = {start}
    order: list[int] = []
    queue: deque[int] = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, ()):
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return order
