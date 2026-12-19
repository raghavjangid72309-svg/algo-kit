"""Matrix transpose."""

from __future__ import annotations


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    """Return the transpose of a non-empty rectangular matrix."""
    if not matrix or not matrix[0]:
        return []
    rows, cols = len(matrix), len(matrix[0])
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]
