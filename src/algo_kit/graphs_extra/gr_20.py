"""Single-source shortest paths in a weighted DAG."""

from __future__ import annotations

from collections import deque


def dag_shortest_paths(
    n: int, edges: list[tuple[int, int, int]], src: int
) -> list[int]:
    """Return shortest distances from src in DAG (-1 for unreachable)."""
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v, w in edges:
        adj[u].append((v, w))
        indeg[v] += 1
    q = deque([i for i in range(n) if indeg[i] == 0])
    topo: list[int] = []
    while q:
        u = q.popleft()
        topo.append(u)
        for v, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    inf = 10**18
    dist = [inf] * n
    dist[src] = 0
    for u in topo:
        if dist[u] == inf:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return [-1 if d == inf else d for d in dist]
