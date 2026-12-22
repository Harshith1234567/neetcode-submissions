class Solution:
    def calPoints(self, operations: List[str]) -> int:
        li=[]
        res=0

        for op in operations:
            if op == '+':
                res+=li[-1]+li[-2]
                li.append(li[-1]+li[-2])
                

            elif op=='D':
                res+=(li[-1]+li[-1])
                li.append(2*li[-1])
            
            elif op=='C':
                res-=li[-1]
                li.pop()

            else:
                li.append(int(op))

        return sum(li)

        