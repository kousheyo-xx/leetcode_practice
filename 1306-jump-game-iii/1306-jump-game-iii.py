class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        self.n=len(arr)
        return self.jump(arr,start)

    def jump(self,arr,i):
        if (i<0 or i>=self.n or arr[i]==-1):
            return False
        if arr[i]==0:
            return True
        r=arr[i]
        arr[i]=-1
        return (self.jump(arr,i-r) or self.jump(arr,i+r))
