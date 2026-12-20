from __future__ import annotations
def prefix_products(nums: list[int], mod: int | None = None) -> list[int]:
    out = [1]
    for x in nums:
        v = out[-1] * x
        out.append(v % mod if mod is not None else v)
    return out
