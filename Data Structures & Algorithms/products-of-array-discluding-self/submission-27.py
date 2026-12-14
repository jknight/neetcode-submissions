class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        out = []
        total = 1
        # lag by 1 from left
        for num in nums:
            out.append(total)
            total *= num
        # lag by 1 from right
        total = 1
        for i in range(len(nums) -1, -1, -1): 
            out[i] *= total
            total *= nums[i]
        return out