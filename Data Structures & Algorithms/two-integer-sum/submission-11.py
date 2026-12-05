"""
Complexity analysis:
two passes through nums, linear, so O(N*N) = O(N^2)
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) < 2: return []
        track = {}
        for i, num in enumerate(nums):
            print("i:",i," / num:", num)
            need = target - num
            if need in track:
                return [track[need], i]
            track[num] = i
        return []
  