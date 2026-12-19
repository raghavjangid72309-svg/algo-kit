"""Topological sort using Kahn's algorithm."""

from __future__ import annotations

from collections import deque


def topo_sort(num_nodes: int, edges: list[tuple[int, int]]) -> list[int]:
    """Return a valid topological ordering, or [] if a cycle exists."""
    adj: list[list[int]] = [[] for _ in range(num_nodes)]
    indegree = [0] * num_nodes
    for u, v in edges:
        adj[u].append(v)
        indegree[v] += 1

    queue: deque[int] = deque(i for i in range(num_nodes) if indegree[i] == 0)
    order: list[int] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == num_nodes else []
