class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best_min = 1000000000
        best = 0
        for i in prices:
            if i < best_min: best_min = i
            if i - best_min > best: best = i - best_min

        print(best)
        return best
