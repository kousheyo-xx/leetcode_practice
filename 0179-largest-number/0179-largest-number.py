class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        n=len(nums)
        nums=list(map(str,nums))
        for i in range(n-1):
            swap=False
            for j in range(n-i-1):
                if nums[j]+nums[j+1]<nums[j+1]+nums[j]:
                    nums[j],nums[j+1]=nums[j+1],nums[j]
                    swap=True
            if not swap:
                break
        if nums[0]=='0':
            return nums[0]
        return "".join(nums)