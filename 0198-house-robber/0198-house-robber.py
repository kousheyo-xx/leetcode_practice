class Solution:
    def rob(self, nums: list[int]) -> int:
        memo={}
        n=len(nums)
        def dfs(i):
            if i in memo:
                return memo[i]
            if i>=n:
                return 0
            memo[i]=max(nums[i]+dfs(i+2),dfs(i+1))
            return memo[i]
        return dfs(0)