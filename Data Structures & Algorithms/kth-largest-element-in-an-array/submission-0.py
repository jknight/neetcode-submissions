import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        l = [ -i for i in nums]
        heapq.heapify(l)
        for i in range(k-1): 
            heapq.heappop(l)
        return -heapq.heappop(l) 
        