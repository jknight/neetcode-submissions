class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # define left and right pointers
        low = 0
        high = len(nums) - 1
        # keep going until they converge
        while low <= high:
            # find centerpoint
            mid = (high+low)//2
            # if we've got it, return it
            if target == nums[mid]: return mid 
            # discard the upper half
            if target < nums[mid]:
                high = mid - 1
            # discard the lower half
            elif target > nums[mid]:
                low = mid + 1
        return -1