class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        maxJump=nums[0]
        for i in range(1,n):
            if i>maxJump:
                return False
            maxJump=max(i+nums[i],maxJump)
        return True