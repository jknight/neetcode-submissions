class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        out = [] 
        total = 1
        for i in nums:
            out.append(total)
            total *= i

        total = 1
        for i in range(len(nums) - 1, -1, -1):
            out[i] *= total 
            total *= nums[i]
        return out