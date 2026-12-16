
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for token in strs:
            key = ''.join(sorted(token))
            if key not in groups.keys():
                groups[key] = []
            groups[key].append(token)
        return list(groups.values())