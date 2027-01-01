from collections import deque
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        visits = set(deadends)
        if "0000" in visits:
            return -1
            
        visits.add("0000")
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
                        vals = list(val)
                        vals[i] = move
                        nei = "".join(vals)
                        if nei not in visits:
                            visits.add(nei)
                            q.append(nei)
            turn +=1 
        return -1


                