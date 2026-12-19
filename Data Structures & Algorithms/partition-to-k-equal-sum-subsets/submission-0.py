class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        s=sum(nums)

        t=s//k

        if s%k != 0 or t<max(nums):
            return False

        

        nums.sort(reverse=True)

        dp={(0,)*k}
        for x in nums:
            nxt=set()
            for state in dp:
                for side in range(k):
                    sides=list(state)
                    sides[side]+=x
                    if sides[side]<=t:
                        nxt.add(tuple(sorted(sides)))

            dp=nxt
            if not dp:
                return False

        return (t,)*k in dp