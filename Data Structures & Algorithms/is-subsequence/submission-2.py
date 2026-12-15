class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        hello
        h__e___ll__o
        """
        t_pointer = 0
        for a in s:
            matched = False
            for i in range(t_pointer, len(t), 1):
                test = t[t_pointer]
                if t[i] == a:
                    t_pointer = i+1
                    matched = True
                    break
            if not matched: return False
        return True 
        