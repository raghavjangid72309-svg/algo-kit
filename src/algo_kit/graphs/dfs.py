"""Depth-first search traversal."""

from __future__ import annotations


def dfs(graph: dict[int, list[int]], start: int) -> list[int]:
    """Return nodes reachable from start in iterative DFS order."""
    visited: set[int] = set()
    order: list[int] = []
    stack: list[int] = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for nxt in reversed(graph.get(node, ())):
            if nxt not in visited:
                stack.append(nxt)
    return order
