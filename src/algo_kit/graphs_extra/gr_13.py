"""Find bridges in an undirected graph using Tarjan's algorithm."""

from __future__ import annotations


def find_bridges(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return list of bridge edges (u, v) with u < v."""
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    tin = [-1] * n
    low = [-1] * n
    timer = 0
    bridges: list[tuple[int, int]] = []

    def dfs(u: int, parent: int) -> None:
        nonlocal timer
        timer += 1
        tin[u] = low[u] = timer
        for v in adj[u]:
            if v == parent:
                continue
            if tin[v] != -1:
                low[u] = min(low[u], tin[v])
            else:
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > tin[u]:
                    a, b = (u, v) if u < v else (v, u)
                    bridges.append((a, b))

    for i in range(n):
        if tin[i] == -1:
            dfs(i, -1)
    return sorted(bridges)
