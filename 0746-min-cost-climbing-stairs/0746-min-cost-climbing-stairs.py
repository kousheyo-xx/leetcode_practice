class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n=len(cost)
        dp=[float('inf')]*(n+1)
        dp[0]=0
        for i in range(1,n+1):
            dp[i]=min(dp[i-1]+cost[i-1],dp[i])
            if i>1:
                dp[i]=min(dp[i],dp[i-2]+cost[i-1])
        return min(dp[n],dp[n-1])