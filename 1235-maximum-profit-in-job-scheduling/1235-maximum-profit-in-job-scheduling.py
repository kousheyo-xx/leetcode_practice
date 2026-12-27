class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        def binarySearch(target):
            low,high=0,n
            while low<high:
                mid=low+((high-low)//2)
                if jobs[mid][0]>=target:
                    high=mid
                else:
                    low=mid+1
            return high


        n=len(profit)
        jobs=[[startTime[i],endTime[i],profit[i]] for i in range(n)]
        jobs.sort(key=lambda x:x[0])
        dp=[0]*(n+1)
        for i in range(n-1,-1,-1):
            dp[i]=max(jobs[i][2]+dp[binarySearch(jobs[i][1])],dp[i+1])
        return dp[0]
        
