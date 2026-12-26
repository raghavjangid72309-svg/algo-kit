def counting_sort(nums):
    if not nums: return []
    mn, mx = min(nums), max(nums); counts = [0] * (mx - mn + 1)
    for x in nums: counts[x - mn] += 1
    out = []
    for i, c in enumerate(counts): out.extend([i + mn] * c)
    return out
