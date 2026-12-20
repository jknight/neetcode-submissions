class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        if len(nums) < 2: return True
        """ 
        Correct. That's a clever, concise Python solution.
        However, its worst-case complexity is:
        - Time: O(n log n)
        - Space: O(n)
        return nums == sorted(nums, reverse=True) or nums == sorted(nums)
        """

        # try to establish order 
        potentially_ascending = True 
        potentially_descending = True 
        for i in range(len(nums) - 1):
            if nums[i] > nums[i+1]: 
                potentially_ascending = False
            elif nums[i] < nums[i+1]:
                potentially_descending = False
        return potentially_ascending or potentially_descending


        