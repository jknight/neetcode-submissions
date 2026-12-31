class Solution:
    def isValid(self, s: str) -> bool:
        seen = []
        for c in s:
            if c == '[': seen.append(']')
            elif c == '(': seen.append(')')
            elif c == '{': seen.append('}')
            elif len(seen) == 0 or seen.pop() != c: return False
        return len(seen) == 0
        