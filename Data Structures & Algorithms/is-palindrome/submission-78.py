class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        clean = ''.join([c for c in s if c.isalnum()]).lower()
        return clean == clean[::-1]
        """
        # 2 pointer solution
       
        i, j = 0, len(s) - 1
        # idea, skip [^A-Za-z0-9] chars and if any don't align => False
        while i < j:
            # skip junk
            while i < j and not s[i].isalnum(): i +=1
            while i < j and not s[j].isalnum(): j -=1
            if s[i].lower() != s[j].lower(): return False
            i += 1
            j -= 1
        return True


        