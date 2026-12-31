class MyStack:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()
        
    def push(self, x: int) -> None:
        if self.empty:
            self.q1.append(x)
        else:
            if len(self.q1) == 0:
                self.q2.append(x)
            else:
                self.q1.append(x)

    def pop(self) -> int:
        # if one element left, remove
        if len(self.q1) == 1:
            return self.q1.popleft()
        elif len(self.q2) == 1:
            return self.q2.popleft()

        # if many elements, do some magic
        if len(self.q1) > 0:
            while (len(self.q1) > 1):
                self.q2.append(self.q1.popleft())
            return self.q1.popleft()
        elif len(self.q2) > 0:
            while (len(self.q2) > 1):
                self.q1.append(self.q2.popleft())
            return self.q2.popleft()

    def top(self) -> int:
        # if one element left, peek!
        if len(self.q1) == 1:
            return self.q1[0]
        elif len(self.q2) == 1:
            return self.q2[0]

        # if many elements, do some magic
        if len(self.q1) > 0:
            val = 0
            while (len(self.q1) > 1):
                self.q2.append(self.q1.popleft())
            val = self.q1.popleft()
            self.q2.append(val)
        elif len(self.q2) > 0:
            while (len(self.q2) > 1):
                self.q1.append(self.q2.popleft())
            val = self.q2.popleft()
            self.q1.append(val)
        return val

    def empty(self) -> bool:
        if len(self.q1) == 0 and len(self.q2) == 0:
            return True

        return False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()