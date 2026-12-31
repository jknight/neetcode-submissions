class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # approach: track compliments
        seen = {} # compliment=>idx
        for idx, num in enumerate(nums): 
            compliment = target - num
            if compliment in seen: return [ seen[compliment], idx ]  
            seen[num] = idx
        return [] 
        