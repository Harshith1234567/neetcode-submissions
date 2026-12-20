class Solution:
    def totalNQueens(self, n: int) -> int:
        col=[False] * n
        posDiag=[False] * (n*2)
        negDiag=[False] * (n*2)

        res=[0]

        def back(r):
            if n==r:
                res[0]+=1
                return 

            for c in range(n):
                if col[c] or posDiag[r+c] or negDiag[r-c+n]:
                    continue

                col[c]=True
                posDiag[r+c]=True
                negDiag[r-c+n]=True
                back(r+1)
                col[c]=False
                posDiag[r+c]=False
                negDiag[r-c+n]=False

        back(0)
        return res[0]