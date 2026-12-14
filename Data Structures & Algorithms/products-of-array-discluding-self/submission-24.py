class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # option B: use enumerate in both, symmetric and harder to get wrong
        out = [] # [1] * len(nums)
        total = 1
        for i in nums:
            out.append(total)
            total *= i

        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            out[i] *= suffix
            suffix *= nums[i]
        return out