"""Kruskal's minimum spanning tree weight."""

from __future__ import annotations


def kruskal_mst_weight(n: int, edges: list[tuple[int, int, int]]) -> int:
    """Return MST total weight, or -1 if graph is disconnected."""
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += w
        used += 1
    return total if used == n - 1 or n <= 1 else -1
