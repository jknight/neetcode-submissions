class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        return [val for val, _ in Counter(nums).most_common(k)]
        """

        out = {}
        for i in nums:
            out[i] = out.get(i, 0)  + 1

        out = sorted(out, key=out.get, reverse=True)
        return out[:k] #[val for val, _ in out[:k]]
