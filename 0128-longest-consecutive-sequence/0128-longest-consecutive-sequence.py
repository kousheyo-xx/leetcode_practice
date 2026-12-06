class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums=set(nums)
        maxCount=0
        for num in nums:
            if num-1 not in nums:
                element=num
                count=0
                while element in nums:
                    count+=1
                    element+=1
                maxCount=max(maxCount,count)
        return maxCount