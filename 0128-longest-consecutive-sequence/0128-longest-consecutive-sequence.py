class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums=set(nums)
        ans=0
        for num in nums:
            if num-1 not in nums:
                curr=0
                elm=num
                while elm in nums:
                    curr+=1
                    elm+=1
                ans=max(curr,ans)
        return ans
