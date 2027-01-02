class Solution:
    def countSubstrings(self, s: str) -> int:
        # approach: move out from center
        def expand(left, right) -> int:
            count = 0
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
                count += 1
            return count
        
        res = 0
        for i in range(len(s)):
            res += expand(i, i) # odd lengths
            res += expand(i, i+1) # even lengths
        return res
       