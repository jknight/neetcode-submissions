class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Sell date must be after buy date
        # Need: highest date that's after the lowest date
        cheapest = 1000000000
        best = 0
        for i in prices:
            if i < cheapest: cheapest = i
            if best < i - cheapest: best = i - cheapest
        return best