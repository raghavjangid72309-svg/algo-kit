def quick_sort(nums):
    if len(nums) <= 1: return list(nums)
    p = nums[len(nums) // 2]
    return quick_sort([x for x in nums if x < p]) + [x for x in nums if x == p] + quick_sort([x for x in nums if x > p])
