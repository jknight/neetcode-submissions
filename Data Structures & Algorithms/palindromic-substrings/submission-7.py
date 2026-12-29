class Solution:
    def countSubstrings(self, s: str) -> int:
        
        def expand(i, j):
            count = 0
            # expand OUT
            while i >= 0 and j < len(s) and s[i] == s[j]:
                count += 1
                i -= 1
                j += 1
            return count

        res = 0
        for i in range(len(s)):
            res += expand(i, i) #odd len
            res += expand(i, i+1) #event len
        return res
        