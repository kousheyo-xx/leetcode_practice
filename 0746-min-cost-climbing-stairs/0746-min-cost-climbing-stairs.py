class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        memo={}
        n=len(cost)
        def minClimb(i):
            if i<=1:
                return 0
            if i in memo:
                return memo[i]
            memo[i]=min(cost[i-1]+minClimb(i-1),cost[i-2]+minClimb(i-2))
            return memo[i]
        return minClimb(n)