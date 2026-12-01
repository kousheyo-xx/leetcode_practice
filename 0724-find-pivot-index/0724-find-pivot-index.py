class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n=len(nums)
        prefix=0
        suffix=sum(nums)
        for i in range(n):
            suffix-=nums[i]
            if prefix==suffix:
                return i
            prefix+=nums[i]
        return -1