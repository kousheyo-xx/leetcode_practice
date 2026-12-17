class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        self.n=len(arr)
        self.arr=arr
        return self.dfs(start)

    def dfs(self,i):
        if i<0 or i>=self.n or self.arr[i]==-1:
            return False
        if self.arr[i]==0:
            return True
        jump=self.arr[i]
        self.arr[i]=-1
        return (self.dfs(i-jump) or self.dfs(i+jump))
        