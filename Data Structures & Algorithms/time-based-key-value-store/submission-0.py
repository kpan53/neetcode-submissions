'''
We implement a TimeMap object using a HashMap
    The HashMap has a KVP of ---> Key: key, Value:[(value, timestamp)]

In this problem, if we perform get() on a timestamp that doesn't exist, we return the timestamp that is closest to and less than the timestamp we are looking for

The Binary Search below does keep going even after finding the timestamp, but the code looks cleaner without having three cases and works fine
'''

class TimeMap:

    def __init__(self):
        self.hasher = {} # Key: String, Value: [List of [value, timestamp]]

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hasher:
            self.hasher[key] = []
        self.hasher[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.hasher.get(key, [])

        # Binary Search
        l, r = 0, len(values) - 1
        while l <= r:
            m = (l + r) // 2
            if values[m][1] <= timestamp: # WE are fine if the current values timestamp is less than the target timestamp
                res = values[m][0] # This is the closest timestamp we have seen so far
                l = m + 1
            else:
                r = m - 1
        
        return res



        
