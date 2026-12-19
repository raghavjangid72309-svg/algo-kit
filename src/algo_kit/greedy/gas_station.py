"""Circular gas station starting index."""

from __future__ import annotations


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    """Return starting station index to complete circuit, or -1."""
    if len(gas) != len(cost) or not gas:
        return -1
    total_tank = cur_tank = start = 0
    for i, (g, c) in enumerate(zip(gas, cost)):
        delta = g - c
        total_tank += delta
        cur_tank += delta
        if cur_tank < 0:
            start = i + 1
            cur_tank = 0
    return start if total_tank >= 0 else -1
