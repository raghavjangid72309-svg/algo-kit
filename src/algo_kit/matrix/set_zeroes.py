"""Zero out rows and columns containing zeroes."""

from __future__ import annotations


def set_zeroes(matrix: list[list[int]]) -> list[list[int]]:
    """Return a copy of matrix with zero rows and columns applied."""
    if not matrix or not matrix[0]:
        return [list(row) for row in matrix]
    rows, cols = len(matrix), len(matrix[0])
    out = [list(row) for row in matrix]
    zero_rows = {r for r in range(rows) for c in range(cols) if matrix[r][c] == 0}
    zero_cols = {c for r in range(rows) for c in range(cols) if matrix[r][c] == 0}
    for r in zero_rows:
        for c in range(cols):
            out[r][c] = 0
    for c in zero_cols:
        for r in range(rows):
            out[r][c] = 0
    return out
