class MinStack:

    def __init__(self):
        self.stack = deque()
        self.min_stack = deque()
        

    def push(self, val: int) -> None:
        self.stack.append(val)

        stack_min = self.min_stack[-1] if len(self.min_stack) > 0 else None

        curr_min = stack_min if stack_min is not None else float("inf")

        self.min_stack.append(min(curr_min, val))

    def pop(self) -> None:
        top = self.stack.pop()
        self.minumum = self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.min_stack[-1]
        
