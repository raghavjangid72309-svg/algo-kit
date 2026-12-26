def prefix_sums(nums):
    out = [0]
    for x in nums: out.append(out[-1] + x)
    return out
