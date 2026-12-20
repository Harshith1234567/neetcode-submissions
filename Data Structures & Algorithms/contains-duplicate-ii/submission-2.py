class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        

        memo={}
        if k==0:
            return False

        for i,n in enumerate(nums):
            if n not in memo:
                memo[n]=i

            elif i-memo[n] <=k:
                return True

            else:
                memo[n]=i

        return False
