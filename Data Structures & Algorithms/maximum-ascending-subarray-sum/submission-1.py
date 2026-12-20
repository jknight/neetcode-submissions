class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        if(len(nums) == 0): return 0;
        if(len(nums) == 1): return nums[0];

        running_total = nums[0]
        best = nums[0]

        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                running_total += nums[i]
            else:
                running_total = nums[i]

            best = max(best, running_total)

        return best