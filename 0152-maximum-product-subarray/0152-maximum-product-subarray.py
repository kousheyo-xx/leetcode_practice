class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        minProd,maxProd=nums[0],nums[0]
        ans=nums[0]
        for i in range(1,n):
            tempMin=minProd
            tempMax=maxProd
            minProd=min(tempMin*nums[i],tempMax*nums[i],nums[i])
            maxProd=max(tempMax*nums[i],tempMin*nums[i],nums[i])
            ans=max(ans,maxProd)
        return ans