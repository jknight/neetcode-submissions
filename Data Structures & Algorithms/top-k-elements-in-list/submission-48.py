
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        return [a for a, _ in collections.Counter(nums).most_common(k)] 
   