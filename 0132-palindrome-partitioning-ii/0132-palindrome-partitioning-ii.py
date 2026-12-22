class Solution:
    def minCut(self, s: str) -> int:
        n=len(s)
        dp=[float('inf')]*(n+1)
        dp[0],dp[1]=-1,0
        for i in range(1,n+1):
            for j in range(i):
                if s[j:i]==s[j:i][::-1]:
                    dp[i]=min(dp[i],dp[j]+1)
        return dp[n]
