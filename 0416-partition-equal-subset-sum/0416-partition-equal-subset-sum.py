class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        if sum(nums)%2!=0:
            return False
        n=len(nums)
        seen={0}
        target=sum(nums)/2
        for i in range (n):
            new={s+nums[i] for s in seen}
            seen.update(new)
            if target in seen:
                return True
        return False


