class MinStack:

    def __init__(self):
        self.stack=[]
        self.MinStack=[]
        
    def push(self, value: int) -> None:
        self.stack.append(value)

        if not self.MinStack or self.MinStack[-1]>=value:
            self.MinStack.append(value)
        else:
            self.MinStack.append(self.MinStack[-1])
 
    def pop(self) -> None:
        self.stack.pop()
        self.MinStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.MinStack[-1]

        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()