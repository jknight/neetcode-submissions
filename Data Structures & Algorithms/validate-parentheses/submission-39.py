class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char == '{': stack.append('}')
            elif char == '(': stack.append(')')
            elif char == '[': stack.append(']')

            elif char == ')' and (len(stack) == 0 or stack.pop() != ')'): return False
            elif char == '}' and (len(stack) == 0 or stack.pop() != '}'): return False
            elif char == ']' and (len(stack) == 0 or stack.pop() != ']'): return False

        return len(stack) == 0 