"""Floyd-Warshall all-pairs shortest paths."""

from __future__ import annotations


def floyd_warshall(n: int, edges: list[tuple[int, int, int]]) -> list[list[int]]:
    """Return n x n distance matrix (-1 for unreachable pairs)."""
    inf = 10**18
    dist = [[inf] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik == inf:
                continue
            for j in range(n):
                cand = dik + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand
    return [[-1 if d >= inf // 2 else d for d in row] for row in dist]
