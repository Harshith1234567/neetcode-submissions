class Solution:
    def calPoints(self, operations: List[str]) -> int:
        li=[]

        for op in operations:
            if op == '+':
                li.append(li[-1]+li[-2])

            elif op=='D':
                li.append(2*li[-1])
            
            elif op=='C':
                li.pop()

            else:
                li.append(int(op))

        return sum(li)

        