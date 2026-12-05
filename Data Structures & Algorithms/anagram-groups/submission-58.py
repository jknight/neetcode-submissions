class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        scratch = {}
        for s in strs:
            key = "".join(sorted(s))
            scratch.setdefault(key, []).append(s)

        return list(scratch.values()) 
