class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        minHeap=[]
        for p,c in zip(profits,capital):
            minHeap.append([c,p])
        heapq.heapify(minHeap)
        print(minHeap)
        maxHeap=[]
        
        while k:
            k-=1
            while minHeap and  minHeap[0][0]<=w:
                c,p = heapq.heappop(minHeap)
                heapq.heappush(maxHeap,[-p,c])

            if not maxHeap:
                return w

            w+=(-heapq.heappop(maxHeap)[0])
        return w

            

        