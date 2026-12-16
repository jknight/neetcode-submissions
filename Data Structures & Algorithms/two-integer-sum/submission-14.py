
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for idx, num in enumerate(nums): 
            compliment = target - num
            if compliment in seen:
                # get the index of the compliment
                return [seen[compliment], idx]
            seen[num] = idx
        return []
       












        """ 
        seen = {}  # Maps value to its index
        for idx, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], idx]
            seen[num] = idx
        return []  # In case no solution (though problem guarantees one)
        """ 