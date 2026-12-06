"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        # for i in range(len(grid)):
        #     for j in range(len(grid)):
        #         l= 0 if j==0 else grid[i][j-1]
        #         u=0 if i==0 else grid[i-1][j]
        #         d=0 if (i==0 or j==0) else grid [i-1][j-1]
        #         grid[i][j]=grid[i][j]+l+u-d

        # # print(grid)
        # def getSum(r1,c1,r2,c2):
        #     l=0 if (c1-1)<0 else grid[r2][c1-1]
        #     r=0 if (r1-1) <0 else grid[r1-1][c2]
        #     d=0 if (r1-1<0 or c1-1<0 ) else grid[r1-1][c1-1]
        #     return grid[r2][c2]-l-r+d

        prefix = [row[:] for row in grid]

        for i in range(len(prefix)):
            for j in range(len(prefix)):
                l = 0 if j == 0 else prefix[i][j - 1]
                u = 0 if i == 0 else prefix[i - 1][j]
                d = 0 if (i == 0 or j == 0) else prefix[i - 1][j - 1]
                prefix[i][j] = prefix[i][j] + l + u - d

        def getSum(r1, c1, r2, c2):
            l = 0 if c1 - 1 < 0 else prefix[r2][c1 - 1]
            r = 0 if r1 - 1 < 0 else prefix[r1 - 1][c2]
            d = 0 if (r1 - 1 < 0 or c1 - 1 < 0) else prefix[r1 - 1][c1 - 1]
            return prefix[r2][c2] - l - r + d

        
        def blockSize(r1,r2):
            return ((r2-r1+1)**2)

        def dfs(r1,c1,r2,c2):
            
            
            bs=blockSize(r1,r2)
            gs=getSum(r1,c1,r2,c2)

            if gs==0:
                
                return Node(False, True)
            if gs==bs:
                return Node(True, True)


            mr=r1+((r2-r1)//2)
            mc=c1+((c2-c1)//2)


            return Node(False,False, dfs(r1,c1,mr,mc), dfs(r1,mc+1,mr,c2), dfs(mr+1,c1,r2,mc),dfs(mr+1,mc+1,r2,c2))



        return dfs(0,0,len(grid)-1,len(grid)-1)
