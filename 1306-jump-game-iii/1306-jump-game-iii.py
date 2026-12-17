class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        self.n=len(arr)
        return self.dfs(arr,start)

    def dfs(self,arr,i):
        if i<0 or i>=self.n or arr[i]==-1:
            return False
        if arr[i]==0:
            return True
        jump=arr[i]
        arr[i]=-1
        return (self.dfs(arr,i-jump) or self.dfs(arr,i+jump))