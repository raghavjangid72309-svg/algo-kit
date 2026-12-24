"""Find articulation points in an undirected graph."""

from __future__ import annotations


def find_articulation_points(n: int, edges: list[tuple[int, int]]) -> list[int]:
    """Return sorted list of articulation vertices."""
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    tin = [-1] * n
    low = [-1] * n
    timer = 0
    cuts: set[int] = set()

    def dfs(u: int, parent: int) -> None:
        nonlocal timer
        timer += 1
        tin[u] = low[u] = timer
        children = 0
        for v in adj[u]:
            if v == parent:
                continue
            if tin[v] != -1:
                low[u] = min(low[u], tin[v])
            else:
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] >= tin[u] and parent != -1:
                    cuts.add(u)
                children += 1
        if parent == -1 and children > 1:
            cuts.add(u)

    for i in range(n):
        if tin[i] == -1:
            dfs(i, -1)
    return sorted(cuts)
