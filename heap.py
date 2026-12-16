class Heap:
    items: list[int]
    def __init__(self, items: list[int] = []):
        self.items = items
    def left(self, index: int) -> int | None:
        return self.items[2*index + 1] if 0 <= 2*index + 1 < len(self.items) else None
    def right(self, index: int) -> int | None:
        return self.items[2*index + 2] if 0 <= 2*index + 2 < len(self.items) else None
    def parent(self, index: int) -> int | None:
        return self.items[(index - 1)//2] if 0 <= (index - 1)//2 < len(self.items) else None
    def insert(self, x: int) -> None:
        self.items.append(x)
        i = len(self.items) - 1
        while i > 0 and self.items[(i-1)//2] > self.items[i]:
            self.items[(i-1)//2] , self.items[i] = self.items[i], self.items[(i-1)//2]
            i = (i-1)//2
    def extract_min(self) -> int:
        minimum = self.items[0]
        n = len(self.items)
        self.items[0] = self.items[n-1]
        i = 0
        while True:
            p = min([i, 2*i+1, 2*i+2], key=lambda x:self.items[x])
            if p == i: break
            self.items[i], self.items[p] = self.items[p], self.items[i]
            i = p
        return minimum