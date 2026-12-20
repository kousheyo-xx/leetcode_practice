class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total=sum(nums)
        maxSum,minSum=nums[0],nums[0]
        tempMin,tempMax=nums[0],nums[0]
        n=len(nums)
        for i in range(1,n):
            tempMin=min(nums[i],tempMin+nums[i])
            tempMax=max(nums[i],tempMax+nums[i])
            maxSum=max(tempMax,maxSum)
            minSum=min(tempMin,minSum)
        if maxSum<=0:
            return maxSum
        return max(maxSum,total-minSum)            