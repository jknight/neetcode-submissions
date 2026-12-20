class Solution:
    def check(self, nums: List[int]) -> bool:
        """
        lowest_idx = 0
        for idx, num in enumerate(nums): 
            if num < nums[lowest_idx]: 
                lowest_idx = idx
        print(lowest_idx)
        new = nums[lowest_idx:len(nums)] + nums[0: lowest_idx]
        is_sorted = True
        for i in range(len(new) - 1):
            if new[i] > new[i+1]: return False
        return True
        """
        downsteps = 0
        for i in range(len(nums) - 1):
            if nums[i] > nums[i+1]: downsteps = downsteps + 1
             # Check the wraparound
        if nums[-1] > nums[0]:
            downsteps += 1
        return downsteps <= 1