from __future__ import annotations

def prefix_products(nums: list[int], mod: int | None = None) -> list[int]:
    out = [1]
    for x in nums:
        val = out[-1] * x
        if mod is not None:
            val %= mod
        out.append(val)
    return out
