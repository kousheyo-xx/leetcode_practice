class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        self.n=len(arr)
        return self.solve(arr,start)

    def solve(self,arr,i):
        if i<0 or i>=self.n or arr[i]==-1:
            return False
        if arr[i]==0:
            return True
        jump=arr[i]
        arr[i]=-1
        return (self.solve(arr,i-jump) or self.solve(arr,i+jump))
            