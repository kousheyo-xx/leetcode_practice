class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        n=len(nums)
        total=sum(nums)
        currMin,currMax=nums[0],nums[0]
        minSum,maxSum=currMin,currMax
        for i in range(1,n):
            currMin=min(currMin+nums[i],nums[i])
            currMax=max(currMax+nums[i],nums[i])
            minSum=min(currMin,minSum)
            maxSum=max(currMax,maxSum)
        if maxSum<0:
            return maxSum
        return max(maxSum,total-minSum)