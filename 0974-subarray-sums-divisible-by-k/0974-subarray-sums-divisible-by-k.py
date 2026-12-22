class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        count={0:1}
        n=len(nums)
        currSum=0
        c=0
        for i in range(n):
            currSum+=nums[i]
            rem=currSum%k
            if rem in count:
                c+=count[rem]
            count[rem]=count.get(rem,0)+1
        return c