
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """ 
        this is a 'upside down' problem where we need to track 
        what's needed
        """
        seen = {} # hash map of num => idx
        for idx, num in enumerate(nums): 
            compliment = target - num
            if compliment in seen:
                return [ seen[compliment], idx]
            seen[num] = idx
        return []
