from collections import Counter
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        """
        for n, m in Counter(nums).items():
            if m == 1: return n
        return -1
        """
        return [n for n, m in Counter(nums).items() if m == 1][0]