"""Intersection of two sorted disjoint interval lists."""

from __future__ import annotations


def interval_intersection(
    first: list[tuple[int, int]],
    second: list[tuple[int, int]],
) -> list[tuple[int, int]]:
    """Return overlapping segments between two sorted disjoint interval lists."""
    i = j = 0
    out: list[tuple[int, int]] = []
    while i < len(first) and j < len(second):
        start = max(first[i][0], second[j][0])
        end = min(first[i][1], second[j][1])
        if start <= end:
            out.append((start, end))
        if first[i][1] < second[j][1]:
            i += 1
        else:
            j += 1
    return out
