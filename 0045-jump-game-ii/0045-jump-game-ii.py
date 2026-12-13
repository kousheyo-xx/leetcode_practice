class Solution:
    def jump(self, nums: list[int]) -> int:
        n=len(nums)
        jump=0
        l,r=0,0
        while r<n-1:
            maxJump=0
            for i in range(l,r+1):
                maxJump=max(maxJump,i+nums[i])
            l=r+1
            r=maxJump
            jump+=1
        return jump