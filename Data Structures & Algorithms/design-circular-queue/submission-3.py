class MyCircularQueue:

    def __init__(self, k: int):
        self.li=[-1] * k
        self.l=0
        self.r=0
        self.k=k

    def enQueue(self, value: int) -> bool:
        
        if self.li[self.r]!=-1:
            return False
        self.li[self.r]=value
        self.r=(self.r+1)%self.k
        return True

    def deQueue(self) -> bool:
        if self.li[self.l]==-1:
            return False
        self.li[self.l]=-1
        self.l=(self.l+1)%self.k
        return True
        
        

        
    def Front(self) -> int:
        return self.li[self.l]
        

    def Rear(self) -> int:
        return self.li[(self.r-1)%self.k]
        

    def isEmpty(self) -> bool:
        return self.li[self.l]==-1
        

    def isFull(self) -> bool:
        return self.li[self.l]!=-1 and self.l==(self.r)
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()