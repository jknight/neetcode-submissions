class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target: return mid
            if nums[mid] < target:
                # our mid attempt is too little: move left up
                left = mid + 1
            else:
                # our mid attempt was too much: move right down
                right = mid - 1
        return -1
       