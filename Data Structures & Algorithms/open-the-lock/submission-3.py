from collections import deque
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        visited = set(deadends)
        if "0000" in visited:
            return -1
            
        visited.add("0000")
        q = deque(["0000"])
        turn = 0
        moves = { 
            "0": "91",
            "1": "02",
            "2": "13",
            "3": "24",
            "4": "35",
            "5": "46",
            "6": "57",
            "7": "68",
            "8": "79",
            "9": "80"
        }
        while q: 
            for _ in range(len(q)):
                val = q.popleft()
                if val == target: return turn

                for i in range(4):
                    for move in moves[val[i]]:
                        nei = val[:i] + move + val[i+1:]
                        if nei not in visited:
                            visited.add(nei)
                            q.append(nei)
            turn +=1 
        return -1


                