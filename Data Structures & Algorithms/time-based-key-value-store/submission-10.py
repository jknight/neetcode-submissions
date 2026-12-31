class TimeMap:


    def __init__(self):
        self.vals = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if not key in self.vals:
            self.vals[key] = [(timestamp, value)]
        else:
            self.vals[key].append( (timestamp, value) )

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.vals: return ""
        values = self.vals[key]
        # Binary search for the value
        low = 0
        high = len(values) - 1
        ans = ""
        while low <= high:
            mid = (high+low)//2
            if values[mid][0] <= timestamp: 
                ans = values[mid][1] # possible answer
                low = mid + 1
            else:
                high = mid - 1
        return ans
