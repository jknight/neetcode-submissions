import heapq
from typing import List
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []          # (-value, index): min-heap of negatives == max-heap
        out = []
        for i, x in enumerate(nums):
            heapq.heappush(heap, (-x, i))
            if i >= k - 1:
                while heap[0][1] <= i - k:     # top expired → discard
                    heapq.heappop(heap)
                out.append(-heap[0][0])
        return out
 
