"""Painter's partition minimum completion time."""

from __future__ import annotations

from algo_kit.binary_search_extra.bs_17 import split_array_min_max_sum


def painters_partition_time(boards: list[int], painters: int) -> int:
    """Return minimum time to paint all boards with k painters."""
    return split_array_min_max_sum(boards, painters)
