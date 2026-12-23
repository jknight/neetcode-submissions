import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        seen = []
        for num in nums:
            if len(seen) < k:
                heapq.heappush(seen, num)
            elif seen[0] < num:
                heapq.heappop(seen)
                heapq.heappush(seen, num)

        return seen[0]

        
        