class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights) - 1
        max = 0
        while i < j:
            left = heights[i]
            right = heights[j]
            distance = j - i
            height = min(left, right)
            if distance * height > max:
                max = distance * height
            
            if left < right:
                i += 1
            else:
                j -= 1
        return max
                


        