class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grams = {} # key: sorted, value: list
        for s in strs:
            key = ''.join(sorted(s))
            if key not in grams:
                grams[key] = [] # init to empty list
            grams[key].append(s)
        out = [ v for v in grams.values()]
        return out 
        