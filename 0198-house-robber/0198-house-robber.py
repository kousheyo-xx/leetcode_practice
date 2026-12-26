class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        a,b=0,nums[0]
        for i in range(1,n):
            a,b=b,max(a+nums[i],b)
        return b