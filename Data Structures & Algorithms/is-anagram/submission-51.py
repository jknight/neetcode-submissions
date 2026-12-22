from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # - Time: O(n log n), assuming equal-length strings.
        # - Space: O(n).
        #return sorted(s) == sorted(t)
        
        # Better O(n)
        return Counter(s) == Counter(t)
        