class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:
        n=len(arr)
        memo={}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i>=n:
                return 0
            curr_max=arr[i]
            res=0
            for j in range(i,min(len(arr),i+k)):
                curr_max=max(curr_max,arr[j])
                window_size=(j-i+1)
                res=max(dfs(j+1)+(window_size*curr_max),res)
            memo[i]=res
            return memo[i]
        return dfs(0)