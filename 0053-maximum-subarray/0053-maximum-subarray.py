class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n=len(nums)
        currSum,maxSum=nums[0],nums[0]
        for i in range(1,n):
            currSum=max(currSum+nums[i],nums[i])
            maxSum=max(maxSum,currSum)
        return maxSum