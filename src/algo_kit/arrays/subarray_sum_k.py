def count_subarrays_sum_k(nums, k):
    counts = {0: 1}; cur = ans = 0
    for x in nums:
        cur += x; ans += counts.get(cur - k, 0); counts[cur] = counts.get(cur, 0) + 1
    return ans
