class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        minP,maxP=nums[0],nums[0]
        ans=nums[0]
        for i in range(1,n):
            tempMin=minP
            tempMax=maxP
            minP=min(tempMin*nums[i],tempMax*nums[i],nums[i])
            maxP=max(tempMin*nums[i],tempMax*nums[i],nums[i])
            ans=max(ans,maxP)
        return ans