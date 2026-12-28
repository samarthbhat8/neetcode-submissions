class MyQueue:

    def __init__(self):
        self.a = []
        self.b = []

    def push(self, x: int) -> None:
        self.a.append(x)

    def pop(self) -> int:
        self.b = []
        while self.a:
            self.b.append(self.a.pop())
        result = self.b.pop()
        self.a = []
        while self.b:
            self.a.append(self.b.pop())
        return result

    def peek(self) -> int:
        self.b = []
        while self.a:
            self.b.append(self.a.pop())
        result = self.b[-1]
        self.a = []
        while self.b:
            self.a.append(self.b.pop())
        return result

    def empty(self) -> bool:
        return not self.a and not self.b


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()