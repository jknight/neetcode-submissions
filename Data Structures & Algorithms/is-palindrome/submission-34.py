class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = re.sub(r'[^A-Za-z0-9]', "", s)
        left = clean[0:len(clean)//2]
        right = clean[len(clean)//2: len(clean)]
        for i in range(len(left)):
            l = left[i:i+1]
            r = right[len(right) - i - 1] 
            if l.upper() != r.upper(): return False
        return True 
        