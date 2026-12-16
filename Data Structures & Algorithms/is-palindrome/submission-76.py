class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = [x.lower() for x in s if x.isalnum()]
        return clean == clean[::-1]
       