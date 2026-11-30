class Solution:
    def maxArea(self, heights: List[int]) -> int:

        r = len(heights) - 1
        l = 0
        maxH = 0

        while l < r:
            height = (r - l) * min(heights[l], heights[r])
            maxH = max(maxH, height)

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return maxH

        