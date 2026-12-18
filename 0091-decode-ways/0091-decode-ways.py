class Solution:
    def numDecodings(self, s: str) -> int:
        memo={}
        def dfs(n):
            if n in memo:
                return memo[n]
            if n==len(s):
                return 1
            if s[n]=='0':
                return 0
            memo[n]=dfs(n+1)
            if (n+1<len(s) and (10<=int(s[n:n+2])<=26)):
                memo[n]+=dfs(n+2)
            return memo[n]
        return dfs(0)
        