class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        
        li=[]

        for num,s,e in trips:
            li.append([s,num])
            li.append([e,-num])

        li.sort()
        cur=0

        for pos,val in li:
            cur+=val

            if cur>capacity:
                return False

        return True