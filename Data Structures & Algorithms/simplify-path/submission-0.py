class Solution:
    def simplifyPath(self, path: str) -> str:

        li=path.split('/')
        res=[]
        # print(li)

        for ele in li:
            if ele==''or ele=='.':
                continue
            if ele=='..':
                if len(res)==0:
                    continue
                res.pop()
            else:
                res.append(ele)



        return '/'+'/'.join(res)
        