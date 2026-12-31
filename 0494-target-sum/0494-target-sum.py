class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        seen={0:1}
        n=len(nums)
        for i in range(n):
            newSeen={}
            for s,count in seen.items():
                newSeen[s+nums[i]]=newSeen.get(s+nums[i],0)+count
                newSeen[s-nums[i]]=newSeen.get(s-nums[i],0)+count
            seen=newSeen
        return seen.get(target,0)