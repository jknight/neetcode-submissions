
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        matches = {}
        for s in strs:
            t = ''.join(sorted(s))
            if t not in matches:
                matches[t] = []
            matches[t].append(s)
        return list(matches.values())