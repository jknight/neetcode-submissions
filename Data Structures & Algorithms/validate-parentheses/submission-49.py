class Solution:
    def isValid(self, s: str) -> bool:
        seen = []
        for c in s:
            if c == '{': seen.append('}')
            elif c == '[': seen.append(']')
            elif c == '(': seen.append(')')

            elif (c == ')' and (len(seen) == 0 or seen.pop() != ')') or
                c == '}' and (len(seen) == 0 or seen.pop() != '}') or
                c == ']' and (len(seen) == 0 or seen.pop() != ']')) : 
                    return False
        return len(seen) == 0 

        