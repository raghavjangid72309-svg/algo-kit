from __future__ import annotations
import heapq
def kth_smallest_matrix(matrix: list[list[int]], k: int) -> int:
    h = [(row[0], r, 0) for r, row in enumerate(matrix) if row]
    heapq.heapify(h)
    val = 0
    for _ in range(k):
        val, r, c = heapq.heappop(h)
        if c + 1 < len(matrix[r]): heapq.heappush(h, (matrix[r][c + 1], r, c + 1))
    return val
