"""Single-source shortest paths using Dijkstra's algorithm."""

from __future__ import annotations

import heapq


def dijkstra(
    num_nodes: int,
    edges: list[tuple[int, int, int]],
    source: int,
) -> list[int | None]:
    """Return shortest distance from source to each node (None if unreachable)."""
    adj: list[list[tuple[int, int]]] = [[] for _ in range(num_nodes)]
    for u, v, w in edges:
        if w < 0:
            raise ValueError("Dijkstra requires non-negative edge weights")
        adj[u].append((v, w))

    dist: list[int | None] = [None] * num_nodes
    dist[source] = 0
    heap: list[tuple[int, int]] = [(0, source)]

    while heap:
        cur_dist, u = heapq.heappop(heap)
        best = dist[u]
        if best is None or cur_dist > best:
            continue
        for v, w in adj[u]:
            cand = cur_dist + w
            v_best = dist[v]
            if v_best is None or cand < v_best:
                dist[v] = cand
                heapq.heappush(heap, (cand, v))

    return dist
