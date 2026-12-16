#from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # First pass: map sorted string to list of indices
        groups = {}
        for idx, s in enumerate(strs):
            key = ''.join(sorted(s))
            if key not in groups:
                groups[key] = []
            groups[key].append(idx)

        # Second pass: build the result using the indices
        result = []
        for indices in groups.values():
            result.append([strs[i] for i in indices])
        return result