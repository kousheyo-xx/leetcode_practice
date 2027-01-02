class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        if sum(nums)%2!=0:
            return False
        target=sum(nums)//2
        n=len(nums)
        seen={0}
        for i in range(n):
            newSeen=set()
            for s in seen:
                newSeen.add(s+nums[i])
            seen.update(newSeen)
            if target in seen:
                return True
        return False
            