"""Staircase search in row- and column-sorted matrices."""

from __future__ import annotations


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    """Return True if target exists in a row/col-sorted matrix."""
    if not matrix or not matrix[0]:
        return False
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        val = matrix[r][c]
        if val == target:
            return True
        if val > target:
            c -= 1
        else:
            r += 1
    return False
