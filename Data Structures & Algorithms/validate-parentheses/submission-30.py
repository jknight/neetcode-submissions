class Solution:
    def isValid(self, s: str) -> bool:
        parens = []
        for char in s:
            if char == '[': parens.append(']')
            elif char == '{': parens.append('}')
            elif char == '(': parens.append(')')
            elif char == ']' and (not parens or parens.pop() != ']'): return False
            elif char == '}' and (not parens or parens.pop() != '}'): return False
            elif char == ')' and (not parens or parens.pop() != ')'): return False
        return len(parens) == 0
           