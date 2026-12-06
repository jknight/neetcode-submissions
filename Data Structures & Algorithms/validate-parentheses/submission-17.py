class Solution:
    def isValid(self, s: str) -> bool:
        track = []
        for j in s: 
            if j == '[': track.append('[')
            if j == '(': track.append('(')
            if j == '{': track.append('{')
            if j == ']':
                if not track or track.pop() != '[': return False
            if j == ')':
                if not track or track.pop() != '(': return False
            if j == '}':
                if not track or track.pop() != '{': return False
        return not track 
        