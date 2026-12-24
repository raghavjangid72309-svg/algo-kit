"""Prim's minimum spanning tree weight."""

from __future__ import annotations

import heapq


def prim_mst_weight(n: int, edges: list[tuple[int, int, int]]) -> int:
    """Return MST total weight using Prim's algorithm, or -1 if disconnected."""
    if n == 0:
        return 0
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    visited = [False] * n
    pq: list[tuple[int, int]] = [(0, 0)]
    total = 0
    count = 0
    while pq and count < n:
        w, u = heapq.heappop(pq)
        if visited[u]:
            continue
        visited[u] = True
        total += w
        count += 1
        for v, ew in adj[u]:
            if not visited[v]:
                heapq.heappush(pq, (ew, v))
    return total if count == n else -1
