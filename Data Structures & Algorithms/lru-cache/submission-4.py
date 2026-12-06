class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

    def get(self, key: int) -> int:
        val = self.cache.get(key, -1)
        if val != -1:
            del self.cache[key]
            self.cache[key] = val
        return val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            del self.cache[key]
        self.cache[key] = value
        if len(self.cache) > self.cap:
            del self.cache[next(iter(self.cache.keys()))]
