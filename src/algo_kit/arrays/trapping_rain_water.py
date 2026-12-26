def trap_water(heights):
    l, r = 0, len(heights) - 1; lm = rm = ans = 0
    while l < r:
        if heights[l] < heights[r]:
            lm = max(lm, heights[l]); ans += lm - heights[l]; l += 1
        else:
            rm = max(rm, heights[r]); ans += rm - heights[r]; r -= 1
    return ans
