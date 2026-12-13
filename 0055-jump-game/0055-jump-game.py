class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        maxJump=0
        for i in range(n):
            if i>maxJump:
                return False
            maxJump=max(maxJump,i+nums[i])
        return True