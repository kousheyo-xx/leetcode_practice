class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n=len(nums)
        currSum=nums[0]
        bestSum=currSum
        for i in range(1,n):
            currSum=max(currSum+nums[i],nums[i])
            bestSum=max(currSum,bestSum)
        return bestSum