class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        n=len(profit)
        jobs=[[startTime[i],endTime[i],profit[i]] for i in range(n)]
        jobs.sort(key=lambda x:x[0])
        memo={}

        def binarySearch(target):
            low,high=0,n
            while low<high:
                mid=low+((high-low)//2)
                if jobs[mid][0]>=target:
                    high=mid
                else:
                    low=mid+1
            return high
        
        def dfs(i):
            if i in memo:
                return memo[i]
            if i >=n:
                return 0
            memo[i]=max(jobs[i][2]+dfs(binarySearch(jobs[i][1])),dfs(i+1))
            return memo[i]
        
        return dfs(0)