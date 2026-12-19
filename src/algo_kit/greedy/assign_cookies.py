"""Maximize content children with cookie sizes."""

from __future__ import annotations


def find_content_children(greed: list[int], cookies: list[int]) -> int:
    """Return max number of children whose greed factor is satisfied."""
    greed_sorted = sorted(greed)
    cookies_sorted = sorted(cookies)
    child = cookie = 0
    while child < len(greed_sorted) and cookie < len(cookies_sorted):
        if cookies_sorted[cookie] >= greed_sorted[child]:
            child += 1
        cookie += 1
    return child
