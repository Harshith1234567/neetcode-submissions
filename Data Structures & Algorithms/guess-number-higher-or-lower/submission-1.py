# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        m=n//2
        l=0
        r=n
        x=guess(m)

        while x!=0:
            if x==-1:
                r=m-1
            else:
                l=m+1
            m=(l+r)//2
            x=guess(m)


        return m
        