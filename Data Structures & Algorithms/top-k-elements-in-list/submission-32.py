class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        out = {}
        for i in nums:
            out[i] = out.get(i, 0)  + 1

        out = sorted(out.items(), key=lambda item: item[1], reverse=True)
        return [val for val, _ in out[:k]]
