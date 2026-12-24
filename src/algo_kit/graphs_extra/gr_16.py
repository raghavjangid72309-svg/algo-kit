"""Bellman-Ford shortest paths with negative cycle detection."""

from __future__ import annotations


def bellman_ford(
    n: int, edges: list[tuple[int, int, int]], src: int
) -> list[int] | None:
    """Return shortest distances from src, or None if negative cycle reachable."""
    dist = [float("inf")] * n
    dist[src] = 0
    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None
    return [int(d) if d != float("inf") else -1 for d in dist]
