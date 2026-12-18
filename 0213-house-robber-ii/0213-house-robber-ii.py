class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]
        
        def robHouse(nums):
            memo={}
                
            def dp(n):
                if n<0:
                    return 0
                if n in memo:
                    return memo[n]
                memo[n]=max(nums[n]+dp(n-2),dp(n-1))
                return memo[n]
            return dp(len(nums)-1)

        ans=max(robHouse(nums[:-1]),robHouse(nums[1:]))
        return ans


