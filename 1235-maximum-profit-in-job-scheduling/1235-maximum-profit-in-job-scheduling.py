class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        self.jobs=[[startTime[i],endTime[i],profit[i]] for i in range(len(startTime))]
        self.jobs.sort(key=lambda x:x[0])
        memo={}
        def dfs(i):
            if i>=len(self.jobs):
                return 0
            if i in memo:
                return memo[i]
            memo[i]=max(self.jobs[i][2]+dfs(self.binarySearch(self.jobs[i][1])),dfs(i+1))
            return memo[i]
        return dfs(0)

    def binarySearch(self,target):
        low,high=0,len(self.jobs)
        while low<high:
            mid=low+((high-low)//2)
            if self.jobs[mid][0]>=target:
                high=mid
            else:
                low=mid+1
        return low