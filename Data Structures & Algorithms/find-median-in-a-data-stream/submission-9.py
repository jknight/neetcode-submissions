import heapq

class MedianFinder:

    def __init__(self):
        self.left = [] # max-based, use negative push/pop
        self.right = [] # min-based, standard push/pop

    def addNum(self, num: int) -> None:
        # always push to left initially
        heapq.heappush(self.left, -num)

        # transfer larges from left to right
        heapq.heappush(self.right, -heapq.heappop(self.left))

        # rebalance
        if len(self.right) > len(self.left) + 1:
            heapq.heappush(self.left, -heapq.heappop(self.right)) 


    def findMedian(self) -> float:
        # even?
        if len(self.left) == len(self.right):
            return (-self.left[0] + self.right[0]) / 2
        return self.right[0]
       