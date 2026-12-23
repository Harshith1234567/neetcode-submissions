class MyStack:

    def __init__(self):
        self.li=deque()
        

    def push(self, x: int) -> None:
        self.li.append(x)
        for _ in range((len(self.li))-1):
            self.li.append(self.li.popleft())
        

    def pop(self) -> int:
        return self.li.popleft()
        

    def top(self) -> int:
        return self.li[0]
        

    def empty(self) -> bool:
        return len(self.li) ==0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()