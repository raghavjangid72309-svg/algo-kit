def move_zeroes(nums):
    w = 0
    for i, x in enumerate(nums):
        if x != 0: nums[w], nums[i] = nums[i], nums[w]; w += 1
    return nums
