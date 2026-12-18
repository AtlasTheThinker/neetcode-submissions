class MinStack:

    def __init__(self):
        self.length = 0
        self.stack = []
        self.min_val = None
        

    def push(self, val: int) -> None:
        self.stack.insert(0, val)
        self.length += 1
        if self.min_val is None or self.min_val > val:
            self.min_val = val
        print('[PUSH]' ,self.stack)
        
    def pop(self) -> None:
        popped = None
        if self.length > 0:
            popped = self.stack.pop(0)
            self.length -= 1
            self.min_val = min(self.stack) if self.length > 0 else None
        print('[POP]', self.stack, popped)

    def top(self) -> int:
        if self.length > 0:
            return self.stack[0]
        print('[TOP]', self.stack[0])

    def getMin(self) -> int:
        print('[GET_MIN]', self.min_val)
        return self.min_val

        
