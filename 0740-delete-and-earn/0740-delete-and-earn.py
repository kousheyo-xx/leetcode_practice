class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        memo={}
        points=[0]*(max(nums)+1)
        for num in nums:
            points[num]+=num
        def dfs(n):
            if n in memo:
                return memo[n]
            if n<0:
                return 0
            memo[n]=max(points[n]+dfs(n-2),dfs(n-1))
            return memo[n]
        return dfs(len(points)-1)