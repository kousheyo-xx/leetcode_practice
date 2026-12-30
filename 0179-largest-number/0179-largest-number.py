class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        nums=list(map(str,nums))
        n=len(nums)
        for i in range(n-1):
            for j in range(n-i-1):
                if nums[j]+nums[j+1]<nums[j+1]+nums[j]:
                    nums[j],nums[j+1]=nums[j+1],nums[j]
        if nums[0]=='0':
            return '0'
        return ''.join(nums).lstrip('0')