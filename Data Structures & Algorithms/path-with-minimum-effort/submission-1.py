class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows,cols=len(heights),len(heights[0])

        minHeap=[[0,0,0]]
        visit=set()
        direction = [[0,-1],[0,1],[1,0],[-1,0]]

        while minHeap:

            diff,r,c=heapq.heappop(minHeap)

            if (r,c) in visit:
                continue
            
            visit.add((r,c))

            if r==rows-1 and c==cols-1:
                return diff

            for x,y in direction:
                p=x+r
                q=y+c
                if p<0 or q<0 or p>=rows or q>=cols or (p,q) in visit:
                    continue

                mdiff=max(diff,abs(heights[r][c]- heights[p][q]))
                heapq.heappush(minHeap, [mdiff,p,q])
        return 0