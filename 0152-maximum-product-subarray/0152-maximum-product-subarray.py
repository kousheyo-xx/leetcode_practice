class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        maxP,minP=nums[0],nums[0]
        ans=nums[0]
        for i in range(1,n):
            tempMin=minP
            tempMax=maxP
            minP=min(nums[i],tempMin*nums[i],tempMax*nums[i])
            maxP=max(nums[i],tempMin*nums[i],tempMax*nums[i])
            ans=max(ans,maxP)
        return ans