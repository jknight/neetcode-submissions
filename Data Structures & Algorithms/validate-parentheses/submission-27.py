class Solution:
    def isValid(self, s: str) -> bool:
        parens = []
        for c in s:
            if c == '[': parens.append(']')
            elif c == '(': parens.append(')')
            elif c == '{': parens.append('}')
            elif not parens or parens.pop() != c: return False
        return not parens 
        