class Solution:
    def jump(self, nums: list[int]) -> int:
        n=len(nums)
        jumps=0
        l,r=0,0
        while r<n-1:
            maxJump=0
            for i in range(l,r+1):
                maxJump=max(maxJump,i+nums[i])
            l=r+1
            r=maxJump
            jumps+=1
        return jumps