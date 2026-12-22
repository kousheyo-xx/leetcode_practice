class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        count=Counter(nums)
        nums=sorted(list(set(nums)))
        earn1,earn2=0,0
        n=len(nums)
        for i in range(n):
            points=nums[i]*count[nums[i]]
            if i>0 and nums[i]==nums[i-1]+1:
                temp=earn2
                earn2=max(points+earn1,earn2)
                earn1=temp
            else:
                temp=earn2
                earn2=points+earn2
                earn1=temp
        return earn2