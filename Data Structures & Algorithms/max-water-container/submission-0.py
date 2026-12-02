class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0 , len(heights) - 1
        max_water = 0
        while l < r:
            width = r - l
            h = min(heights[l], heights[r])
            area = width * h
            max_water = max(max_water, area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max_water