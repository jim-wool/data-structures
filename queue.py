class Queue:
    items: list[int]
    def __init__(self, items: list[int] = []):
        self.items = items
    def enqueue(self, x: int) -> None:
        self.items.append(x)
    def dequeue(self) -> int:
        x = self.items[0]
        self.items = self.items[1:]
        return x
    def peek(self) -> int:
        return self.items[0]
    def is_empty(self) -> bool:
        return self.items == []
    