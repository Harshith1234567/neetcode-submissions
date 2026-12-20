class Solution:
    def totalNQueens(self, n: int) -> int:
        col=[0]
        posDiag=[0]
        negDiag=[0]

        res=[0]

        def back(r):
            if n==r:
                res[0]+=1
                return 

            for c in range(n):
                if (col[0] & (1<<c) )or (posDiag[0] & (1<<r+c)) or (negDiag[0] & (1<<r-c+n)):
                    continue

                col[0]^=(1<<c)
                posDiag[0]^=(1<<r+c)
                negDiag[0]^=(1<<r-c+n)
                back(r+1)
                col[0]^=(1<<c)
                posDiag[0]^=(1<<r+c)
                negDiag[0]^=(1<<r-c+n)

        back(0)
        return res[0] 