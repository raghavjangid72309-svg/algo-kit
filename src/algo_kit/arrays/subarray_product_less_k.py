def count_subarrays_product_less_k(nums, k):
    if k <= 1: return 0
    prod = 1; left = ans = 0
    for right, val in enumerate(nums):
        prod *= val
        while prod >= k: prod //= nums[left]; left += 1
        ans += right - left + 1
    return ans
