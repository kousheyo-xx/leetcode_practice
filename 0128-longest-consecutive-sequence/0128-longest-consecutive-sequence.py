class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums=set(nums)
        ans=0
        for val in nums:
            if val-1 not in nums:
                num=val
                count=0
                while num in nums:
                    count+=1
                    num+=1
                ans=max(ans,count)
        return ans