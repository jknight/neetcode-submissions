class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for num in nums:
            if num not in seen: 
                seen[num] = 0
            seen[num] = seen[num] + 1
        sorted_desc = sorted(seen.items(), key=lambda item: item[1], reverse=True)
        keys = [pair[0] for pair in sorted_desc]  # Extract all keys
        return keys[:k]  # Return the first K keys

        