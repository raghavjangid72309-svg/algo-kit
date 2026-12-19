"""Directed graph cycle detection via 3-color DFS."""

from __future__ import annotations


def has_cycle_directed(num_nodes: int, edges: list[tuple[int, int]]) -> bool:
    """Return True if a directed graph contains at least one cycle."""
    adj: list[list[int]] = [[] for _ in range(num_nodes)]
    for u, v in edges:
        adj[u].append(v)

    # 0 = unvisited, 1 = visiting, 2 = visited
    state = [0] * num_nodes

    def visit(node: int) -> bool:
        if state[node] == 1:
            return True
        if state[node] == 2:
            return False
        state[node] = 1
        for nxt in adj[node]:
            if visit(nxt):
                return True
        state[node] = 2
        return False

    return any(visit(i) for i in range(num_nodes))
