class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        seen={0:1}
        n=len(nums)
        for i in range(n):
            temp={}
            for num in seen:
                temp[num+nums[i]]=temp.get(num+nums[i],0)+seen[num]
                temp[num-nums[i]]=temp.get(num-nums[i],0)+seen[num]
            seen=temp
        return seen.get(target,0)
