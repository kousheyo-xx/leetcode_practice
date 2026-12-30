class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        freq=Counter(nums)
        nums=sorted(list(set(nums)))
        n=len(nums)
        dp=[0]*(n+1)
        dp[0]=0
        dp[1]=nums[0]*freq[nums[0]]
        for i in range(2,n+1):
            pts=nums[i-1]*(freq[nums[i-1]])
            if nums[i-1]==nums[i-2]+1:
                dp[i]=max(dp[i-1],dp[i-2]+pts)
            else:
                dp[i]=dp[i-1]+pts
        return dp[n]
