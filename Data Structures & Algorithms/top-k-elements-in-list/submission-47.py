from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        return [a for a, _ in Counter(nums).most_common(k)] 
        """
        count = {}
        for num in nums:
            if not num in count:
                count[num] = 0
            count[num] += 1
        heap = [(-freq, num) for num, freq in count.items()]
        heapq.heapify(heap)
        out = []
        for i in range(k):
            freq, num = heapq.heappop(heap)
            out.append(num)
        return out
        