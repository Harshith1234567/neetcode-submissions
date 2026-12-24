class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
       

        
        memo=defaultdict(int)

        for x,y in trust:
            memo[x]-=1
            memo[y]+=1

        for i in range(1,n+1):
            if memo[i] == n-1:
                return i

        return -1


        