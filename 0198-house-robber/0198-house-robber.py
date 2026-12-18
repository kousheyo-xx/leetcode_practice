class Solution:
    def rob(self, nums: list[int]) -> int:
        memo={}
        def robHouse(n):
            if n<0:
                return 0
            if n in memo:
                return memo[n]
            memo[n]=max(nums[n]+robHouse(n-2),robHouse(n-1))
            return memo[n]
        return robHouse(len(nums)-1)