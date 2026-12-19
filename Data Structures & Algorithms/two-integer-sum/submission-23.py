class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Track compliment
        seen = {} # compliment => index
        for idx, num in enumerate(nums): 
            compliment = target - num
            if compliment in seen:
                return [ seen[compliment], idx]
            seen[num] = idx
        return []
        