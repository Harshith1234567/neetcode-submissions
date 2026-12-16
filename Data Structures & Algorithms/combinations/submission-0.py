class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        
        res=[]
        def dfs(cur,val):
            # print('out',cur,val)
            if len(cur)==k:
                res.append(cur.copy())

                return
            if len(cur)>k or val>n:
                # print(cur,val)
                return
            
            
            
            dfs(cur+[val],val+1)
            dfs(cur,val+1)



        dfs([],1)

        return res
        