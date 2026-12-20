class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        return nums == sorted(nums, reverse=True) or nums == sorted(nums)
        