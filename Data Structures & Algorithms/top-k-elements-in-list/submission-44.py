
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        return [num for num, freq in Counter(nums).most_common(k)]
""" 
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            if not num in counts: counts[num] = 0g
            counts[num] = counts[num] + 1

        heap = []
        for num, freq in counts.items():
            heapq.heappush(heap, (freq, num))

            if len(heap) > k:
                heapq.heappop(heap)
        out = []
        for freq, num in heap: out.append(num)
        return out
        #return [num for freq, num in heap]
"""