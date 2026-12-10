
class Solution:
    def reorganizeString(self, s: str) -> str:
        freq={}
        maxv=0
        maxk=0
        for c in s:
            t=ord(c)-ord('a')
            freq[t]=freq.get(t,0)+1
            if maxv<freq[t]:
                maxv=freq[t]
                maxk=t
        res=[''] * len(s)


        if maxv>(len(s)+1)//2:
            
            return ''

        idx=0
        maxc= chr(maxk + ord('a'))

        while freq[maxk]>0:
            res[idx] =maxc
            idx+=2
            freq[maxk]-=1

        for i in range(26):
            while i in freq and freq[i]>0:
                if idx>=len(s):
                    idx=1

                res[idx] = chr(i+ord('a'))
                idx+=2
                freq[i]-=1


        return ''.join(res)








        