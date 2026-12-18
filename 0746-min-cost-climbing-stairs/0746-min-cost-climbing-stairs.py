class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        memo={}
        def climb(n):
            if n<=1:
                return 0
            if n in memo:
                return memo[n]
            memo[n]=min(cost[n-1]+climb(n-1),cost[n-2]+climb(n-2))
            return memo[n]
        return climb(len(cost))