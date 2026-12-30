class Solution:
    def countSubstrings(self, s: str) -> int:

        # push left + right *outward* looking for balanced matches
        def expand(left, right): 
            count = 0 
            while left >= 0 and right < len(s)  and s[left] == s[right]:
                left -= 1
                right += 1
                count += 1
            return count
        res = 0 
        for i in range(len(s)): 
            res += expand(i, i) # odd lengths
            res += expand(i, i+1) # even lengths
        return res
