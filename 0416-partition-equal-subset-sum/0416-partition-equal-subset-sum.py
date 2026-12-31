class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        n=len(nums)
        total=sum(nums)
        if total%2!=0:
            return False
        target=total/2
        seen={0}
        for i in range(n):
            newSeen={s+nums[i] for s in seen}
            if target in newSeen:
                return True
            seen.update(newSeen)
        return False