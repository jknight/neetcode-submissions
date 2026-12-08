class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        check = [None] * (n + 1)
        for i in nums:
            check[i] = True
        for i in range(len(check)):
            if check[i] is None: 
                print(i)
                return i
        return -1