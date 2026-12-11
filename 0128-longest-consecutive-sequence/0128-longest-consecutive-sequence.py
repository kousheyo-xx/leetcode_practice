class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums=set(nums)
        ans=0
        for num in nums:
            if num-1 not in nums:
                element=num
                curr=0
                while element in nums:
                    curr+=1
                    element+=1
                ans=max(ans,curr)
        return ans