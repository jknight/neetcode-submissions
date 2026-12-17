import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-s for s in stones]
        # bin tree, [0] is always smallest
        heapq.heapify(heap)
        while len(heap) > 1:
            first = -(heapq.heappop(heap))
            second = -(heapq.heappop(heap))
            if first > second:
                heapq.heappush(heap, -(first - second))

        if len(heap) > 0:
            return -heap[0]
        return 0 