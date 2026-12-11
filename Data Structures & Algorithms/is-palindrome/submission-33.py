class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = re.sub(r'[^A-Za-z0-9]', "", s)
        print("clean ", clean)
        left = clean[0:len(clean)//2]
        right = clean[len(clean)//2: len(clean)]
        print("left: ", left, " right: ", right)
        for i in range(len(left)):
            l = left[i:i+1]
            r = right[len(right) - i - 1] 
            print("l: ", l, " r: ", r)
            if l.upper() != r.upper(): return False
        return True 
        