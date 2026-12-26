class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        graph=defaultdict(list)
        indegree=defaultdict(int)

        for x,y in prerequisites:

            graph[x].append(y)
            indegree[y]+=1

        memo={}



        def dfs(i):
 
            if i in memo:
                
                return memo[i]
            t=set()
            t.add(i)

            for x in graph[i]:

                t|=dfs(x)



            memo[i]=t

            return t
        




        for i in range(numCourses):
            if indegree[i]==0:
                dfs(i)

        res=[]

        for x, y in queries:
            res.append(y in memo[x])


        return res