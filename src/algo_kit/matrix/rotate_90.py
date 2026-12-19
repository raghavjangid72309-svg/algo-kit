"""Rotate square matrix 90 degrees clockwise."""

from __future__ import annotations


def rotate_clockwise(matrix: list[list[int]]) -> list[list[int]]:
    """Return a new matrix rotated 90 degrees clockwise."""
    if not matrix:
        return []
    n = len(matrix)
    rotated = [[matrix[n - 1 - c][r] for c in range(n)] for r in range(n)]
    return rotated
