"""Bipartite graph check via 2-coloring BFS."""

from __future__ import annotations

from collections import deque


def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    """Return True if undirected graph on [0, n) is 2-colorable."""
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        q: deque[int] = deque([start])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True
