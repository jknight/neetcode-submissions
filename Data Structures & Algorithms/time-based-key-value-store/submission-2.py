class TimeMap:

    def __init__(self):
        self.vals = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.vals:
            self.vals[key] = []

        self.vals[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        keys = self.vals.get(key, [])
        left = 0
        right = len(keys) - 1
        maybe = ""

        while left <= right:
            mid = (left + right) // 2
            ts, val = keys[mid]

            if ts <= timestamp:
                maybe = val
                left = mid + 1
            else:
                right = mid - 1

        return maybe