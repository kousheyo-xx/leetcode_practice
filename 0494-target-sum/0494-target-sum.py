class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        seen={0:1}
        n=len(nums)
        for i in range(n):
            newSeen={}
            for s,val in seen.items():
                newSeen[s+nums[i]]=newSeen.get(s+nums[i],0)+val
                newSeen[s-nums[i]]=newSeen.get(s-nums[i],0)+val
            seen=newSeen
        return seen.get(target,0)