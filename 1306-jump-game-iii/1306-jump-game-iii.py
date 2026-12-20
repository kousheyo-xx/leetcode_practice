class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        n=len(arr)

        def dfs(i):
            if i<0 or i>=n or arr[i]==-1:
                return False
            if arr[i]==0:
                return True
            jump=arr[i]
            arr[i]=-1
            return (dfs(i+jump) or dfs(i-jump))

        return dfs(start)