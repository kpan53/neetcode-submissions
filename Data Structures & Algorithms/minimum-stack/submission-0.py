class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        # Val is updated to either the minimum of itself or the top of minStack (whichever is smaller) if minStack is non-empty.
            # If it is empty, we can just use val again since that'll always choose val as the min (the else case)
        val = min(val, self.minStack[-1] if self.minStack else val)
        self.minStack.append(val) # This is now holds the minimum at the corresponding position

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    '''
    We want to keep track of the minimum value at each point in the stack
        WE can do this by just creating another stack that holds those values at position
    Why do we need to keep track of the minimum value at each position?
        Because if we were to pop minimum value, we wouldn't know what the new minimum value is if we only kept this information stores as a variable
            This is why if we pop from the stack, we can also pop from the correspoing minValue stack and know immediately what the new minimum should be
    '''
    def getMin(self) -> int:
        return self.minStack[-1]
