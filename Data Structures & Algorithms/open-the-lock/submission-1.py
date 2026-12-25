class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if target =='0000':
            return 0

        visit =set(deadends)
        if '0000' in deadends:
            return -1

        q=deque(['0000'])
        visit.add('0000')
        s=0

        while q:
            s+=1
            n=len(q)
            for _ in range(n):
                l=q.popleft()
                for i in range(4):
                    for j in [1,-1]:
                        d=str(( int(l[i]) + j + 10 )%10)
                        nex=l[:i]+d+l[i+1:]
                        if nex in visit:
                            continue
                        if nex ==target:
                            return s
                        q.append(nex)
                        visit.add(nex)

        return -1