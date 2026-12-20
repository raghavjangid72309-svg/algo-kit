from __future__ import annotations
def summary_ranges(nums: list[int]) -> list[str]:
    if not nums: return []
    out, start = [], nums[0]
    for i in range(1, len(nums) + 1):
        if i == len(nums) or nums[i] != nums[i - 1] + 1:
            end = nums[i - 1]
            out.append(f"{start}" if start == end else f"{start}->{end}")
            if i < len(nums): start = nums[i]
    return out
