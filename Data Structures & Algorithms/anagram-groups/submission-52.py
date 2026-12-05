class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        scratch = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in scratch:
                scratch[key] = []
            scratch[key].append(s)
        return list(scratch.values())
