"""
Complexity analysis:
two passes through nums, linear, so O(N*N) = O(N^2)
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) < 2: return []
        for i in range(len(nums)): 
            for j in range(i+1,len(nums)): 
                if i == j: continue
                if nums[i] + nums[j] == target:
                    return [i,j]
        return []
  