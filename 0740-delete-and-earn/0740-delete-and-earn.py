class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        freq=Counter(nums)
        nums=sorted(list(set(nums)))
        n=len(nums)
        earn1,earn2=0,0
        for i in range(n):
            pts=nums[i]*freq[nums[i]]
            if i>0 and nums[i]==nums[i-1]+1:
                temp=earn2
                earn2=max(earn2,earn1+pts)
                earn1=temp
            else:
               earn1=earn2
               earn2+=pts
        return earn2