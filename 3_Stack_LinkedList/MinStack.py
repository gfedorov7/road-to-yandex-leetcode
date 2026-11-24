class MinStack:

    def __init__(self):
        self.stack = []
        self.min_idx = -1
        self.mins = {}

    def push(self, value: int) -> None:
        if self.min_idx == -1 or self.stack[self.min_idx] > value:
            mn = len(self.stack)
            self.mins[mn] = self.min_idx
            self.min_idx = mn
        self.stack.append(value)

    def pop(self) -> None:
        self.stack.pop(-1)
        if len(self.stack) == self.min_idx:
            self.min_idx = self.mins[len(self.stack)]
            del self.mins[len(self.stack)]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.stack[self.min_idx]
