class Stack:
    items: list[int]
    def __init__(self, items: list[int] = []):
        self.items =items
    def append(self, x: int) -> None:
        self.items.append(x)
    def pop(self) -> int:
        return self.pop()
    def is_empty(self) -> bool:
        return self.items == []
    def peek(self) -> int:
        return self.items[-1]