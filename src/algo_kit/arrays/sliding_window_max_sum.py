def max_window_sum(nums, k):
    if k <= 0 or len(nums) < k: return None
    cur = best = sum(nums[:k])
    for i in range(k, len(nums)):
        cur += nums[i] - nums[i - k]
        if cur > best: best = cur
    return best
