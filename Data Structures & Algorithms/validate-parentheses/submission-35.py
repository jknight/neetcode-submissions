class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {'(': ')', '[': ']', '{': '}'}

        for c in s:
            if c in pairs:
                stack.append(pairs[c])
            elif len(stack) == 0 or stack.pop() != c:
                return False

        return not stack
           