class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res=cur=0
        memo={0:1}

        for num in nums:
            cur+=num

            diff=cur-k

            res+=memo.get(diff,0)
            memo[cur]=1+memo.get(cur,0)

        return res
        