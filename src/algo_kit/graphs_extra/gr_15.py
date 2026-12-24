"""Strongly connected components via Kosaraju's algorithm."""

from __future__ import annotations


def kosaraju_scc(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    """Return sorted list of strongly connected components."""
    adj: list[list[int]] = [[] for _ in range(n)]
    rev: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        rev[v].append(u)

    visited = [False] * n
    order: list[int] = []

    def dfs1(u: int) -> None:
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                dfs1(v)
        order.append(u)

    for i in range(n):
        if not visited[i]:
            dfs1(i)

    visited = [False] * n
    sccs: list[list[int]] = []

    def dfs2(u: int, comp: list[int]) -> None:
        visited[u] = True
        comp.append(u)
        for v in rev[u]:
            if not visited[v]:
                dfs2(v, comp)

    for u in reversed(order):
        if not visited[u]:
            comp: list[int] = []
            dfs2(u, comp)
            sccs.append(sorted(comp))

    return sorted(sccs)
