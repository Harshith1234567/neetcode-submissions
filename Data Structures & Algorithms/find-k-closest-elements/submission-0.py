import bisect

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        idx=bisect.bisect_left(arr, x)
        if idx==0:
            return arr[:k]


        l=idx-1 

        r=idx

        t=k
        while k :
            # print(l,r)
            if l>=0 and (r>=len(arr) or abs(arr[l]-x)<=abs(arr[r]-x)):
                print('l')
                l-=1
            else:
                print('r')
                r+=1
            k-=1

        # print(l+1,r)
        # print(arr[l+1:l+t+1])
        return arr[l+1:l+t+1]