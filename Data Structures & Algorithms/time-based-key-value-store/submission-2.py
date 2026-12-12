class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.timemap:
            self.timemap[key][timestamp] = value
        else:
            self.timemap[key] = {timestamp: value}

    def get(self, key: str, timestamp: int) -> str:
        if key in self.timemap:
            if timestamp in self.timemap[key]:
                return self.timemap[key][timestamp]
            else:
                res = ""
                timestamps = list(self.timemap[key].keys())
                l = 0
                r = len(timestamps)-1
                while l <= r:
                    m = l + ((r-l)//2)
                    if timestamps[m] <= timestamp:
                        res = timestamps[m]
                        l = m+1
                    else:
                        r = m-1

                print(res)
                if res!="":
                    return self.timemap[key][res]

        return ""
