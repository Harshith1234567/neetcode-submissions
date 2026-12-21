class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        l=0
        cur=0
        mini=float('inf')

        for r in range(len(nums)):
            cur+=nums[r]
            while cur>=target:
                mini=min(r-l+1,mini)
                
                cur-=nums[l]
                l+=1
        return mini if mini != float('inf') else 0

            
                

        