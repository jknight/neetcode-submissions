class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = re.sub(r'[^A-Za-z0-9]', "", s)
        mid = len(clean) // 2
        #left = clean[0:len(clean)//2]
        #right = clean[len(clean)//2: len(clean)]
        for i in range(mid):
            l = clean[i:i+1]
            r = clean[len(clean) - i -1 ] 
            print("l:" , l, " r:", r)
            if l.upper() != r.upper(): return False
        return True 
        